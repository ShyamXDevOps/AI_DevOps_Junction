import json

TOOLS = [
    {
        "name": "get_service_health",
        "description": "Read-only lookup of service health status in staging.",
        "inputSchema": {
            "type": "object",
            "properties": {"service": {"type": "string"}},
            "required": ["service"],
        },
    }
]

HEALTH_DATA = {"payments-api": "DEGRADED (p99=1.8s)", "auth-service": "HEALTHY (p99=42ms)"}


def handle_rpc(request: dict) -> dict:
    req_id = request.get("id")
    method = request.get("method")
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = request.get("params", {})
        if params.get("name") == "get_service_health":
            svc = params.get("arguments", {}).get("service", "")
            status = HEALTH_DATA.get(svc, "UNKNOWN")
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": f"{svc}: {status}"}]},
            }
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": "Method or tool not found"}}


def main():
    reqs = [
        {"jsonrpc": "2.0", "id": 1, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {"name": "get_service_health", "arguments": {"service": "payments-api"}},
        },
    ]
    for r in reqs:
        print("--> REQUEST :", json.dumps(r))
        print("<-- RESPONSE:", json.dumps(handle_rpc(r)))
        print()


if __name__ == "__main__":
    main()
