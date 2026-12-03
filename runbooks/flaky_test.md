# Runbook: Flaky Test Passes After Retry

## Symptoms (what the log looks like)
- Initial test execution fails with a transient error on attempt 1.
- Automatic retry runner triggers attempt 2 on the exact same commit SHA and exits with status 0 (PASSED / RERUN).
- CI pipeline completes with a warning/yellow status rather than a hard failure, and total job duration spikes above baseline.


## Likely root cause
Non-deterministic timing, async race conditions (such as hardcoded sleep() calls), or leaked shared state between tests running in parallel. Because no code changed between attempts, the failure is environmental or concurrency-driven rather than a deterministic logic regression.

## Steps
1. Check historical flake rate of past 7 days. 
2. Isolate and reproduce locally: InspInspect the Attempt 1 trace, then run the test in isolation and under stress.
3. Fix or quarantine: Replace static waits with explicit polling and If it fails often, quarantine the test and open a ticket.
