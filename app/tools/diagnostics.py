"""Safe demonstration tools: read-only checks over submitted incident text.
Never run arbitrary shell commands or mutate production infrastructure here.
"""
def inspect_incident(description: str):
    text = description.lower()
    findings = []
    rules = [
        (("timeout", "latency", "slow"), "Latency/timeout signal: inspect dependency latency and connection pools."),
        (("500", "5xx", "internal server"), "HTTP 5xx signal: inspect application errors and recent deployments."),
        (("memory", "oom", "out of memory"), "Memory pressure signal: inspect memory trend and process limits."),
        (("database", "sql", "deadlock", "query"), "Database signal: inspect locks, slow queries, indexes and connection count."),
        (("disk", "space", "filesystem"), "Disk pressure signal: inspect filesystem utilization and log growth."),
    ]
    for keywords, message in rules:
        if any(word in text for word in keywords):
            findings.append(message)
    return findings or ["No known signature detected; collect timestamps, service name and correlated logs."]

def propose_action(severity: str):
    """Proposal only. Execution requires a human operator outside this demo."""
    if severity == "CRITICAL":
        return "Page the on-call engineer and follow the critical-incident runbook."
    return "Assign to the service owner and monitor after applying an approved runbook."
