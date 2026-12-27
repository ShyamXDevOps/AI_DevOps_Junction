# Read-only ReAct agent simulation (zero dependencies)

MOCK_CLUSTER = {
    "payments-api": {
        "status": "CrashLoopBackOff",
        "exit_code": 137,
        "memory_limit": "256Mi",
        "recent_deploy": "v2.4.1 (10 min ago)",
        "logs": "java.lang.OutOfMemoryError: Java heap space",
    }
}

READ_ONLY_TOOLS = {
    "get_pod_status": lambda svc: {k: MOCK_CLUSTER[svc][k] for k in ("status", "exit_code", "memory_limit")},
    "get_pod_logs": lambda svc: {"logs": MOCK_CLUSTER[svc]["logs"]},
    "get_recent_deploy": lambda svc: {"recent_deploy": MOCK_CLUSTER[svc]["recent_deploy"]},
}


def run_agent(service: str, max_steps: int = 5):
    observations = {}
    plan = ["get_pod_status", "get_pod_logs", "get_recent_deploy"]

    print(f"=== ReAct Investigation: {service} (max_steps={max_steps}) ===\n")
    for step, tool_name in enumerate(plan, start=1):
        if step > max_steps:
            print("STOP: max_steps reached.")
            break
        print(f"[Step {step}] Thought: Need {tool_name} to narrow down root cause.")
        print(f"[Step {step}] Action : {tool_name}('{service}') [READ-ONLY]")
        obs = READ_ONLY_TOOLS[tool_name](service)
        observations[tool_name] = obs
        print(f"[Step {step}] Observe: {obs}\n")

    print("=== Proposed Recommendation (NOT auto-executed) ===")
    print("Finding   : Exit code 137 + OutOfMemoryError after deploy v2.4.1 (limit=256Mi).")
    print("Suggestion: Review heap usage in v2.4.1 or propose a PR raising memory limit / rolling back.")
    print("Approval  : Human approval required before modifying cluster state.")


if __name__ == "__main__":
    run_agent("payments-api")
