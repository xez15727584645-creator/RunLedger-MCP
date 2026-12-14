import json
import tempfile
import unittest
from pathlib import Path
from demo import run
from server import execute, load


class Tests(unittest.TestCase):
    def test_process(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "events.jsonl"
            init, tools, best, diff = run(path)
            self.assertEqual(len(tools["tools"]), 3)
            self.assertEqual(json.loads(best["content"][0]["text"])["winner"], "lite")
            self.assertEqual(json.loads(diff["content"][0]["text"])["delta"]["latency_ms"], -6)
            self.assertEqual(len(path.read_text().splitlines()), 2)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            execute({}, "best_under", dict(score="x", cost="y", limit=True))

    def test_infeasible(self):
        result = execute(load(Path("runs.json")), "best_under",
                         dict(score="accuracy", cost="latency_ms", limit=1))
        self.assertIsNone(result["winner"])
