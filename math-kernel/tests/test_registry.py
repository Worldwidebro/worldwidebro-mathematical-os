import json
from pathlib import Path
def test_registry():
    p=Path(__file__).resolve().parents[2]/"registries/EQUATION_REGISTRY.yaml"
    entries=json.loads(p.read_text())["entries"]
    assert len(entries)==150
    assert len({e["id"] for e in entries})==150
    assert [e["anatomy"] for e in entries[:7]]==["spine","heart","brain","eyes","skin","voice","soul"]
