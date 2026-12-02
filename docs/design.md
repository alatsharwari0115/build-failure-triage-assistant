# Design: LLM Build-Failure Triage Assistant

## Goal
A service that takes a **failed CI log** and returns **(1) the probable root cause and (2) the next troubleshooting steps from the team's runbook**, so an on-call engineer can resolve the failure faster.

## API
`POST /triage`

**Request**

| Field | Required | Example |
|---|---|---|
| `log_text` | yes | the failed build or test output |
| `job_name` | yes | `payments-service-ci` |
| `branch` | no | `main` |
| `environment` | no | `staging` |
| `recent_changes` | no | `"upgraded requests 2.31 -> 2.32"` |

**Response**

| Field | Notes |
|---|---|
| `root_cause` | text |
| `confidence` | `low`, `medium` or `high`: how sure the service is, not severity |
| `steps` | list of next troubleshooting steps |
| `runbook_used` | nullable. `null` when no runbook matched; `steps` then says so |

## Scope decisions (version 1)
- Which APIs were called stays inside `log_text`; the LLM reads it there. No separate parsing.
- No deploy or dependency-change detection. `recent_changes` is free text supplied by the caller.
- Sample logs and runbooks are **made up**. No real employer data.
- The LLM call sits behind one small function, so the provider can be swapped (Gemini free tier first).

## Build order
1. 5-8 sample runbooks (text files)
2. FastAPI skeleton with `POST /triage` returning a fixed fake answer
3. Eval cases (15-25 labeled failures) and a script that scores them against the endpoint; first score is the baseline
4. Dockerfile, CI, short README
5. Retrieval: match the log to the best runbook
6. LLM call combined with the retrieved runbook
7. Final README with measured results
8. Stretch: MCP tool server wrapping "search runbook" and "fetch log"; decide after step 7, once results are measured
9. Database: none in version 1 (runbooks stored as files); revisit Postgres after step 7

## Success measure
Share of eval cases where the service picks the correct runbook and states the correct root cause, reported against the fake-answer baseline. Numbers go in the README only after they are measured.
