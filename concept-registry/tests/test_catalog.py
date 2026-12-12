import sys,unittest,copy,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from catalog import load,validate,search
class CatalogTests(unittest.TestCase):
    def setUp(self): self.records=load()
    def test_inventory(self): self.assertEqual(validate(self.records),{"records":541,"occurrences":572})
    def test_math_references(self):
        source=json.loads((Path(__file__).resolve().parents[2]/"registries/EQUATION_REGISTRY.yaml").read_text())["entries"]
        self.assertEqual({r["id"] for r in self.records if "mathematics" in r["domains"]},{r["id"] for r in source})
    def test_search(self): self.assertEqual(search(self.records," ACTIVE LISTENING ")[0]["name"],"Active Listening")
    def test_unknown(self): self.assertEqual(search(self.records,"nonexistent-xyz"),[])
    def test_duplicate(self):
        with self.assertRaises(ValueError): validate(self.records+[self.records[0]])
    def test_provenance(self):
        r=copy.deepcopy(self.records);r[0]["sources"]=[]
        with self.assertRaises(ValueError): validate(r)
    def test_promotion(self):
        r=copy.deepcopy(self.records);r[0]["status"]="operational"
        with self.assertRaises(ValueError): validate(r)
    def test_cross_domain(self): self.assertIn("assessment",search(self.records,"Active Listening")[0]["domains"])
    def test_empty_search(self):
        with self.assertRaises(ValueError): search(self.records," ")
