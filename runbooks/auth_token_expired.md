# Runbook: Expired or Invalid Authentication Token

## Symptoms (what the log looks like)
- API integration tests, artifact pulls, or deployment steps fail with `HTTP 401 Unauthorized`, `403 Forbidden`, or `"token expired"` / `"invalid_grant"`.
- Tests that previously passed suddenly start failing across all branches without any changes to application code.
- Error trace points to an authorization header, OAuth refresh call, or service account credential check.

## Likely root cause
A static API key, personal access token (PAT), or cloud service account secret stored in CI credentials reached its expiration date or was rotated without updating the pipeline.

## Steps
1. Check the expiration timestamp and permissions/scopes of the token or service account referenced in the failing step.
2. Generate a new token or rotate the credential in the upstream identity provider/API dashboard.
3. Update the secret value in the CI secret manager and re-run the failed workflow to confirm authentication succeeds.
