# Runbook: Database latency
1. Confirm whether latency affects one query, one service or all workloads.
2. Inspect CPU, memory, I/O, active sessions, blocking and deadlocks.
3. Review query plans and recent schema, index or statistics changes.
4. Check connection pool saturation and network latency.
5. Capture evidence before proposing index or query changes.
6. Test changes in staging and use the formal change process for production.
Never kill sessions or modify production schema automatically.
