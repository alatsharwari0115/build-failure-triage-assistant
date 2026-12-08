# Build-Failure Triage Assistant

![test](https://github.com/alatsharwari0115/build-failure-triage-assistant/actions/workflows/tests.yml/badge.svg)

A service that takes a failed CI log and returns a probable root cause and runbook steps. Status: in progress.

## API
| Method | Path | Description |
|---|---|---|
| POST | `/triage` | Returns a probable root cause and next steps for a failed CI log |

Currently returns a fixed placeholder answer; retrieval and LLM analysis are the next steps.

Example request body for `POST /triage`:

```json
{
  "log_text": "FAILED tests/test_checkout.py::test_apply_coupon - AssertionError: expected 200, got 503",
  "job_name": "payments-service-ci",
  "branch": "main",
  "environment": "demo",
  "recent_changes": "3.2->3.3"
}
```
Example response from `POST /triage`:
```json
{
  "root_cause": "flaky tests",
  "confidence": "low",
  "steps": [
    "check historical flakiness rate",
    "isolate and re-run"
  ],
  "runbook_used": null
}
```

## Run Locally
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```
Interactive API docs are at `http://127.0.0.1:8000/docs`.

## Run With Docker
```bash
docker build -t triage-assistant .
docker run -p 8000:8000 triage-assistant
```

## Run Tests
```bash
pytest -v
```

## Evaluation
- 6 labeled failure cases, scored by `eval/run_eval.py`. Baseline with the placeholder endpoint: 0/6 (0%), Dec 7.

## Roadmap
- [x] Design, runbooks, API skeleton, eval harness, Docker, CI
- [ ] Retrieval over runbooks
- [ ] LLM call with the retrieved runbook
- [ ] Measured accuracy