import argparse,json,unicodedata
from pathlib import Path
def normalize(value):
    return unicodedata.normalize("NFKC",value).strip().casefold()
def load(path=None):
    return json.loads(Path(path or Path(__file__).with_name("registry.json")).read_text(encoding="utf-8"))["records"]
def validate(records):
    ids=set(); names=set()
    for r in records:
        key=normalize(r["name"])
        if not key or r["id"] in ids or key in names: raise ValueError("Duplicate or empty identity")
        if r["wiki_link"]!="[["+r["name"]+"]]" or not r["domains"] or not r["sources"]: raise ValueError("Invalid metadata")
        if set(r["domains"])!={s["domain"] for s in r["sources"]}: raise ValueError("Domain provenance mismatch")
        if r["status"]!="catalogued_unverified": raise ValueError("Unsupported promotion")
        ids.add(r["id"]);names.add(key)
    return {"records":len(records),"occurrences":sum(len(r["sources"]) for r in records)}
def search(records,query):
    key=normalize(query)
    if not key: raise ValueError("Empty query")
    return [r for r in records if key in normalize(r["name"]) or key==normalize(r["id"])]
def main():
    p=argparse.ArgumentParser();p.add_argument("command",choices=["search","validate"]);p.add_argument("query",nargs="?");a=p.parse_args()
    records=load();print(json.dumps(validate(records) if a.command=="validate" else search(records,a.query or ""),ensure_ascii=False,indent=2))
if __name__=="__main__":main()
