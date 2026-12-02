# Runbook: No Space Left on Device

## Symptoms (what the log looks like)
- Build, Docker image pull, or test artifact upload fails abruptly with `OSError: [Errno 28] No space left on device` or `ENOSPC`.
- Logs show disk write failures during package extraction, database seeding, or log file generation.
- Failure happens mid-job on a specific runner even when no large files were added to the commit.

## Likely root cause
Exhausted ephemeral storage on the CI runner caused by accumulated Docker layers, uncleaned temporary test artifacts, or oversized build caches from previous runs.

## Steps
1. Check disk usage (`df -h`) and inode exhaustion (`df -i`) on the runner workspace to identify which mount point is full.
2. Purge unused Docker images/volumes (`docker system prune -af`), clear old build caches, and delete temporary test artifacts in `/tmp`.
3. Re-run the job on a clean runner; if disk exhaustion recurs, add a pre-build cleanup step or increase runner volume allocation.
