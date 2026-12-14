import json
import subprocess
import sys
from pathlib import Path


def run(trace):
    requests = [
        ("initialize", {"protocolVersion": "2025-06-18", "clientInfo": {"name": "demo", "version": "1"}, "capabilities": {}}),
        ("notifications/initialized", {}),
        ("tools/list", {}),
        ("tools/call", {"name": "best_under", "arguments": {"score": "accuracy", "cost": "latency_ms", "limit": 20}}),
        ("tools/call", {"name": "compare_runs", "arguments": {"baseline": "base", "candidate": "lite"}}),
    ]
    lines = []
    for i, (method, params) in enumerate(requests):
        request = dict(jsonrpc="2.0", method=method, params=params)
        if not method.startswith("notifications/"):
            request["id"] = i
        lines.append(json.dumps(request))
    with Path(trace).open("x"):
        pass
    proc = subprocess.run([sys.executable, "server.py", "runs.json", "--trace", str(trace)],
                          input="\n".join(lines) + "\n", capture_output=True, text=True,
                          check=True, timeout=10)
    return [json.loads(line)["result"] for line in proc.stdout.splitlines()]


if __name__ == "__main__":
    print(json.dumps(run(sys.argv[1]), indent=2))
