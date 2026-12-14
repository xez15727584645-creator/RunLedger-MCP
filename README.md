# RunLedger MCP · 实验指标工具服务

Ask an MCP client: “延迟不超过 20 ms 时哪个模型准确率最高？和 base 相比如何？” The synthetic demo selects lite (0.86, 18 ms) and reports a 6 ms latency reduction.

## Quick start · Python 3.10+, no dependencies

    python demo.py session.jsonl
    python -m unittest -v

Run from this directory with a fresh output filename. The demo uses a scripted JSON-RPC client and launches a real stdio server. Connect your own MCP client for natural language planning:

    {
      "mcpServers": {
        "runs": {
          "command": "python",
          "args": ["/absolute/path/server.py", "/absolute/path/runs.json"]
        }
      }
    }

Implements the 2025-06-18 tools subset. list_runs discovers metric names. best_under maximizes a score within a cost cap, breaks ties by cost then ID and reports incomplete runs. compare_runs reports candidate minus baseline and lists unpaired metrics. Use the same units across runs. Input is a small local JSON mapping IDs to finite numeric metrics, read once at launch.

Optional --trace PATH appends tool names, arguments, status and elapsed milliseconds. Use a fresh local file per task; arguments may be sensitive. Compatible with [AgentTraceCheck](https://github.com/xez15727584645-creator/AgentTraceCheck).
