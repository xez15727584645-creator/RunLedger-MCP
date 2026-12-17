# RunLedger MCP · 实验指标工具服务

向 MCP 客户端提问“延迟不超过 20 毫秒时，哪个模型的准确率最高？与 base 相比如何？”在合成示例中，工具选出 lite，准确率为 0.86，延迟为 18 毫秒，比 base 低 6 毫秒。

## 快速开始（Python 3.10 及以上版本，仅需标准库）

    python demo.py session.jsonl
    python -m unittest -v

在本目录执行上述命令，输出文件名应未被使用。示例脚本通过 JSON-RPC 客户端启动实际的标准输入输出服务。如需用自然语言规划调用，请在自己的 MCP 客户端中添加以下配置，并替换为本机绝对路径。

    {
      "mcpServers": {
        "runs": {
          "command": "python",
          "args": ["/absolute/path/server.py", "/absolute/path/runs.json"]
        }
      }
    }

服务实现了 MCP 2025-06-18 版本中的部分工具接口。`list_runs` 列出可用指标。`best_under` 在成本上限内选择得分最高的实验，同分时依次按成本和 ID 决定顺序，并报告缺少指标的实验。`compare_runs` 计算候选值减去基线值的差，并列出无法配对的指标。请统一各次实验的指标单位。服务启动时读取一次小型本地 JSON 文件，其中每个实验 ID 对应一组有限数值指标。

可选参数 `--trace PATH` 将工具名、参数、状态和耗时（毫秒）追加到文件中。每个任务请使用单独的新文件，分享前检查参数中的敏感信息。轨迹可用 [AgentTraceCheck](https://github.com/xez15727584645-creator/AgentTraceCheck) 核查。
