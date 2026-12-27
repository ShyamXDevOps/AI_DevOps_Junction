# Interview Questions – MCP & Tool Calling

### 1. What security risks are specific to MCP integrations?
Over-privileged tool scopes, **tool poisoning** (malicious instructions hidden inside tool descriptions), indirect prompt injection via tool outputs, and unauthenticated remote HTTP MCP endpoints. Apply least privilege, schema validation, input/output inspection, and human confirmation for mutating tools.

**Navigation:** [README](README.md)
