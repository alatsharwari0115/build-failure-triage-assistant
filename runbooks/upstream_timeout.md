# Runbook: Upstream Service Timeout

## Symptoms
- Test execution fails with TimeoutError, ConnectTimeout, or HTTP 504 Gateway Timeout when calling an external API, database, or service.
- Failure logs show the request hanging for the exact configured client timeout threshold (e.g., 30.0s) before aborting.
- Multiple unrelated tests hitting the same upstream service fail simultaneously during the same CI run.
- Retries also fail. This separates it from a flaky test, which passes on retry.


## Likely root cause
- Upstream service degradation, network congestion, or a slow cold-start of a dependent container (such as a database or mock server) before it is ready to accept connections.

## Steps
1. Verify dependency service status pages, container startup logs, and whether healthchecks passed before tests began.
2. Check if active database/HTTP connections hit pool limits or if response times spiked across all endpoints.
3. Escalate to the owning infrastructure/service team if the external dependency remains degraded.