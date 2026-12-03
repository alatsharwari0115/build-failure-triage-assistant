from typing import Literal
from fastapi import FastAPI
from pydantic import BaseModel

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
async def triage_log_text(payload: TriageRequest):
    return {'root_cause':'flaky tests','confidence':'low','steps':['check historical flakyness rate', 'isolate and re-run'],'runbook_used':None }