
from pathlib import Path
import json
import sys
from fastapi.testclient import TestClient
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from main import app


client = TestClient(app)
cases_path = Path(__file__).resolve().parent / "cases.json"

def main():
    #load the cases 
    with open(cases_path, "r", encoding="utf-8") as file:
        cases = json.load(file)

    passes = 0

    for case in cases:
        response = client.post('/triage', json={'job_name':case.get('job_name'),'log_text':case.get('log_text'),'branch':case.get("branch")})
        
        if response.status_code == 200:
            actual = response.json()['runbook_used']
            expected = case.get('expected_runbook')

            if actual == expected:
                status = "PASS"
                passes +=1  
            else: 
                status = "FAIL"

            print(f"{case.get('id')} | expected {expected} | got {actual} | {status}")
            
        else:
            print(f"{case.get('id')} | HTTP {response.status_code} | FAIL")

    total = len(cases)
    rate = passes/total if total > 0 else 0.0
    print(f"Score: {passes}/{total} ({rate:.0%})")

if __name__ == "__main__":
    main()
        