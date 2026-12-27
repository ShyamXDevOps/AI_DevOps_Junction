# Notes – Model Context Protocol (MCP)

## 1. Why MCP Exists
Before MCP, every AI app wrote custom glue code for every tool (`N apps × M tools`). MCP standardizes **tool, resource, and prompt discovery & invocation** so any compatible host/client can connect to any MCP server.

## 2. Architecture Roles
- **MCP Host:** The AI application (IDE, chat client, SRE copilot).
- **MCP Client:** Protocol connector inside the host maintaining a session.
- **MCP Server:** Exposes typed **Tools** (callable functions), **Resources** (read-only data), and **Prompts** (reusable templates).

## 3. Common Transports
- **`stdio`:** Local subprocess transport (great for local CLI/IDE integrations).
- **Streamable HTTP:** Remote networked services (requires strong OAuth/TLS/RBAC!).

## 4. Security Essentials
- Treat every tool description and tool output as **untrusted** (watch for tool-poisoning / indirect prompt injection).
- Enforce least-privilege scopes per server & require explicit approval for write/delete tools.
- Never embed long-lived admin tokens inside shared MCP server configs.

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
