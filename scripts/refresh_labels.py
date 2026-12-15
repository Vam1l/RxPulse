import json, pathlib, urllib.request, urllib.parse, re, datetime
NAMES = ("azithromycin", "cephalexin", "ibuprofen", "acetaminophen", "doxycycline")
ROOT = pathlib.Path("data/labels")
ALIASES = {"azithromycin": {"azithromycin", "azithromycin dihydrate", "azithromycin monohydrate"}, "cephalexin": {"cephalexin", "cephalexin monohydrate"}, "doxycycline": {"doxycycline", "doxycycline hyclate", "doxycycline monohydrate"}}
def valid(row, name):
    f = row.get("openfda", {})
    return bool(re.fullmatch(r"[0-9a-fA-F-]{36}", row.get("set_id","")) and f.get("generic_name") and f.get("substance_name") and all(x.strip().lower() in ALIASES.get(name, {name}) for x in f["generic_name"]+f["substance_name"]) and row.get("dosage_and_administration") and f.get("route")==["ORAL"])
def fetch(name):
    query = urllib.parse.urlencode({"search": 'openfda.generic_name:"'+name+'"', "limit": 100})
    with urllib.request.urlopen("https://api.fda.gov/drug/label.json?"+query, timeout=45) as response:
        rows=json.load(response)["results"]
    print(name, "candidate metadata:", json.dumps([{"set_id":r.get("set_id"), "generic":r.get("openfda",{}).get("generic_name"), "substance":r.get("openfda",{}).get("substance_name"), "route":r.get("openfda",{}).get("route"), "has_dosing":bool(r.get("dosage_and_administration"))} for r in rows[:8]]), flush=True)
    rows=sorted((r for r in rows if valid(r,name)),key=lambda r:r.get("effective_time",""),reverse=True)
    if not rows: raise RuntimeError("No identity-verified labels: "+name)
    unique={}
    for r in rows: unique.setdefault(r["set_id"],r)
    return {"source":"openFDA bulk drug labels","review_status":"unreviewed","retrieved_at":datetime.date.today().isoformat(),"results":list(unique.values())[:5]}
def main():
    # Stage every medication before touching any existing snapshot.
    snapshots={name:fetch(name) for name in NAMES}
    assert all(all(valid(r,n) for r in s["results"]) for n,s in snapshots.items())
    ROOT.mkdir(parents=True,exist_ok=True)
    for name,snapshot in snapshots.items():
        target=ROOT/(name+".json")
        tmp=target.with_suffix(".tmp")
        tmp.write_text(json.dumps(snapshot,ensure_ascii=False),encoding="utf-8")
        tmp.replace(target)
        print(name, len(snapshot["results"]), "verified identity records")
if __name__=="__main__":
    main()
