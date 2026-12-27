# Architecture – MCP Host, Client, and Servers

```mermaid
flowchart LR
    Host["MCP Host (IDE / DevOps Copilot)"] --> C1["MCP Client"]
    Host --> C2["MCP Client"]
    C1 -->|JSON-RPC 2.0| S1["GitHub MCP Server (PRs / Issues)"]
    C2 -->|JSON-RPC 2.0| S2["Kubernetes MCP Server (Read-Only Pods/Logs)"]
```

**Navigation:** [README](README.md)
