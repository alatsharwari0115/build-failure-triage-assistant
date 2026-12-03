# Runbook: Missing or Invalid Startup Configuration

## Symptoms
- Application or test runner crashes immediately during initialization before executing any test cases.
- Logs display `KeyError`, `ValueError`, `ValidationError`, or explicit messages like `"environment variable not set"` or `"missing required config"`.
- Fails deterministically across 100% of retries on the same commit.

## Likely root cause
A newly introduced configuration variable was added to the codebase without updating the CI secrets store, `.env.example` template, or deployment manifest.

## Steps
1. Identify the missing key name from the startup stack trace and compare it against recent commits touching config loaders or settings files.
2. Verify that the variable is defined in CI repository secrets, environment variable groups, or the test `.env` fixture.
3. Add the missing key with a valid test value or safe default fallback, then re-trigger the pipeline.
