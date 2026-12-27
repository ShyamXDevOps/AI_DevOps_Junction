TEMPLATES = {
    "incident_triage": (
        "You are a senior SRE. Analyse ONLY the content inside <logs>. "
        "Separate CONFIRMED FACTS from HYPOTHESES. If data is missing, state "
        "'Insufficient evidence'. Never recommend blindly executing destructive commands.\n\n"
        "<logs>\n{data}\n</logs>\n\n"
        "Respond in JSON with keys: severity, summary, facts, hypotheses, next_checks."
    ),
    "dockerfile_review": (
        "You are a container security engineer. Review the Dockerfile inside <dockerfile> "
        "for non-root execution, pinned base image tags, multi-stage builds, and secret exposure.\n\n"
        "<dockerfile>\n{data}\n</dockerfile>\n\n"
        "List findings ordered by severity (HIGH, MEDIUM, LOW) with exact line references."
    ),
}


def build_prompt(template_name: str, data: str) -> str:
    if template_name not in TEMPLATES:
        raise ValueError(f"Unknown template: {template_name}. Choose from: {list(TEMPLATES)}")
    return TEMPLATES[template_name].format(data=data.strip())


def main():
    sample = "2026-12-27 12:00:01 | ERROR | CrashLoopBackOff in pod api-7f9b (exit code 137 - OOMKilled)"
    prompt = build_prompt("incident_triage", sample)
    print("=== GENERATED PROMPT ===\n")
    print(prompt)


if __name__ == "__main__":
    main()
