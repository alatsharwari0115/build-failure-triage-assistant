from fastapi.testclient import TestClient
from main import app


client = TestClient(app)

def test_post_valid_triage_request_returns_200():
    response = client.post('/triage', json ={'log_text': 'Initial test execution fails with a transient error on attempt 1','job_name': 'TestRun1'})
    assert response.status_code == 200
    assert list(response.json().keys()) == ['root_cause', 'confidence', 'steps', 'runbook_used']
   


def test_post_invalid_triage_request_returns_422():
    response = client.post('/triage', json ={'job_name': 'TestRun1'})

    assert response.status_code == 422
    
    error = response.json()['detail']
    assert error[0]['loc'] == ['body', 'log_text']