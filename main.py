from typing import Literal
from fastapi import FastAPI
from pydantic import BaseModel
from runbooks import best_runbook, load_runbooks
 
RUNBOOKS = load_runbooks()

app = FastAPI()


class TriageRequest(BaseModel):
    log_text: str
    job_name: str
    branch: str | None = None
    environment: str | None = None
    recent_changes: str | None = None


class TriageResponse(BaseModel):
    root_cause: str
    confidence: Literal["low","medium","high"]
    steps: list[str]
    runbook_used: str | None = None

@app.post("/triage", response_model=TriageResponse)
def triage_log_text(payload: TriageRequest):
    runbook_name, _ = best_runbook(payload.log_text,RUNBOOKS)

    #if matches
    if runbook_name is not None:
        details = RUNBOOKS[runbook_name]
        return {'root_cause':details['likely_root_cause'],'confidence':'low','steps':details['steps'],'runbook_used':runbook_name }
    
    #if no match
    return {'root_cause':'Unknown issue — no matching runbook found.','confidence':'low','steps':['1. Inspect the full log output manually. 2.Escalate to the on-call or owning team'],'runbook_used': None}