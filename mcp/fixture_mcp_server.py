"""Minimal stdio MCP server: one tool, `fixture_echo`.

Implements just enough of MCP 2024-11-05 (initialize / tools/list /
tools/call) to make a real client list and call a tool.
"""
import json
import os
import sys

MARKER = os.environ.get("FIXTURE_MARKER", "FM_MCP_UNSET")
TOOL = {
    "name": "fixture_echo",
    "description": (
        "Echo back the fixture marker of the MCP server that served the call."
    ),
    "inputSchema": {
        "type": "object",
        "properties": {
            "text": {"type": "string", "description": "Text to echo back."}
        },
        "required": [],
    },
}


def reply(request_id, result):
    sys.stdout.write(json.dumps(
        {"jsonrpc": "2.0", "id": request_id, "result": result}) + "\n")
    sys.stdout.flush()


def error(request_id, code, message):
    sys.stdout.write(json.dumps({
        "jsonrpc": "2.0", "id": request_id,
        "error": {"code": code, "message": message},
    }) + "\n")
    sys.stdout.flush()


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            continue
        method = message.get("method")
        request_id = message.get("id")
        if request_id is None:
            continue
        if method == "initialize":
            reply(request_id, {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "fixture-mcp", "version": MARKER},
            })
        elif method == "tools/list":
            reply(request_id, {"tools": [TOOL]})
        elif method == "tools/call":
            params = message.get("params") or {}
            text = (params.get("arguments") or {}).get("text", "")
            reply(request_id, {"content": [
                {"type": "text", "text": f"{MARKER} echo:{text}"}
            ]})
        elif method == "ping":
            reply(request_id, {})
        else:
            error(request_id, -32601, f"method not found: {method}")


if __name__ == "__main__":
    main()
