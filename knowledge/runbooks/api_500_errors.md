# Runbook: API HTTP 500 errors
1. Record the incident start time, endpoint, request ID and affected region.
2. Compare error rate with the latest deployment and configuration changes.
3. Inspect application logs and distributed traces for exception signatures.
4. Check dependency health, database connection pools and upstream timeouts.
5. If a recent release correlates with the issue, request an authorized rollback review.
6. Validate recovery with health checks and a small synthetic request.
Never execute a rollback without change approval.
