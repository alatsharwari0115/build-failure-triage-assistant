# Runbook: Upstream Service Timeout When Retries Also Fail

## Symptoms (what the log looks like)
- Build fails during the dependency setup step (pip install, npm ci, or apt-get) before any tests execute.
- Logs show ReadTimeoutError, ConnectionTimedOut, or ETIMEDOUT pointing to a package registry URL (e.g., pypi.org, registry.npmjs.org).
-  No application test stack traces appear; the job exits with a non-zero setup code (exit code 1 or 2).


## Likely root cause
- Transient network congestion, rate limiting from public package registries, or a firewall/proxy outage on the CI runner. In containerized builds, missing local dependency caches force full remote downloads that time out under high concurrency.

## Steps
1. Check public registry status pages (e.g., status.python.org or ://npmjs.com) and verify runner outbound network/proxy connectivity.
2. Enable or restore CI dependency caching (actions/cache or local artifact mirror) and increase installer timeout flags (e.g., pip --default-timeout=100).
3. Re-run the failed job; if timeouts persist across multiple runners, escalate to the CI/platform team to inspect network/firewall rules.