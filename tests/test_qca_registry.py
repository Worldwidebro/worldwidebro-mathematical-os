import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT/"registries"/name).read_text(encoding="utf-8"))
class QCATests(unittest.TestCase):
    def test_inventory(self):
        rows=read("QUANTUM_CYBERNETICS_AI_REGISTRY.yaml")["entries"]
        self.assertEqual(len(rows),100)
        self.assertEqual(len({r["id"] for r in rows}),100)
        self.assertEqual(len({r["domain"] for r in rows}),8)
    def test_references(self):
        ids={r["id"] for r in read("EQUATION_REGISTRY.yaml")["entries"]}
        for r in read("QUANTUM_CYBERNETICS_AI_REGISTRY.yaml")["entries"]:
            if r["canonical_math_id"]: self.assertIn(r["canonical_math_id"],ids)
    def test_matrix(self):
        rows=read("QUANTUM_CYBERNETICS_AI_REGISTRY.yaml")["entries"]
        tests=read("EQUATION_TEST_MATRIX.yaml")["tests"]
        self.assertEqual(len(tests),100)
        self.assertEqual({r["id"] for r in rows},{t["entry_id"] for t in tests})
        self.assertTrue(all(t["status"]=="planned" for t in tests))
