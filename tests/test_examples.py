"""Offline documentation checks. Run with Python 3 and PyYAML installed."""
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = {
    "01-attribute-proposal": {
        "type": "entity concept topic source synthesis",
        "status": "draft stable deprecated",
    },
    "09-agent-runtime-control-plane": {
        "stage": "ingest query lint verify",
        "risk_level": "R1 R2 R3",
        "stop_reason": "completed budget_reached awaiting_verification awaiting_human blocked",
        "next_owner": "controller worker verifier human",
    },
}


def follow(page, name):
    links = re.findall(r'\]\(([^)]+)\)', page.read_text(encoding="utf-8"))
    return next((page.parent / link).resolve() for link in links
                if link.endswith("/" + name))


class ExampleTest(unittest.TestCase):
    def test_enum_values(self):
        for suffix in (".md", ".zh-CN.md"):
            quickstart = follow(ROOT / ("README" + suffix), "quickstart/README" + suffix)
            schema = follow(quickstart, "schema/README" + suffix)
            for name, fields in EXAMPLES.items():
                page = follow(schema, name + suffix)
                block = page.read_text(encoding="utf-8").split("```yaml\n", 1)[1].split("```", 1)[0]
                example = yaml.safe_load(block)
                for key, choices in fields.items():
                    with self.subTest(page=page.name, field=key):
                        self.assertIn(example[key], choices.split())


if __name__ == "__main__":
    unittest.main()
