"""Build local label files from official openFDA bulk ZIP downloads.
Usage: python scripts/build_labels.py path/to/downloads/*.zip
Run from repository root. No third-party dependencies.
Only exact single-ingredient labels are accepted; no clinical curation implied.
"""
import json, zipfile, sys, pathlib, re
TARGETS = {"amoxicillin", "azithromycin", "cephalexin", "doxycycline", "clindamycin", "nitrofurantoin", "ciprofloxacin", "metronidazole", "fluconazole", "acyclovir", "valacyclovir", "oseltamivir", "ibuprofen", "acetaminophen", "prednisone", "albuterol", "ondansetron", "cetirizine", "loratadine", "famotidine"}
KEYS = ("boxed_warning", "indications_and_usage", "dosage_and_administration", "dosage_forms_and_strengths", "contraindications", "warnings_and_cautions", "drug_interactions", "use_in_specific_populations", "pregnancy", "nursing_mothers", "adverse_reactions", "clinical_pharmacology", "pediatric_use", "geriatric_use", "renal_impairment", "hepatic_impairment", "set_id", "effective_time", "openfda")
def norm(s):
    return s.strip().casefold()
def main(paths):
    if not paths:
        raise SystemExit("Supply official openFDA drug label ZIP files.")
    rows = {}
    for path in paths:
        with zipfile.ZipFile(path) as archive:
            for member in archive.namelist():
                if not member.endswith(".json"):
                    continue
                with archive.open(member) as f:
                    for row in json.load(f).get("results", []):
                        meta = row.get("openfda", {})
                        names = {norm(n) for n in meta.get("generic_name", [])}
                        substances = {norm(n) for n in meta.get("substance_name", [])}
                        if len(names) != 1 or names != substances:
                            continue
                        name = next(iter(names))
                        if name not in TARGETS or not row.get("set_id"):
                            continue
                        bucket = rows.setdefault(name, {})
                        key = row["set_id"]
                        if key not in bucket or row.get("effective_time", "") > bucket[key].get("effective_time", ""):
                            bucket[key] = {k: row[k] for k in KEYS if k in row}
    out = pathlib.Path("data/labels")
    out.mkdir(parents=True, exist_ok=True)
    for name, bucket in rows.items():
        records = sorted(bucket.values(), key=lambda x: x.get("effective_time", ""), reverse=True)
        (out / (name + ".json")).write_text(json.dumps({"source": "openFDA bulk drug labels", "review_status": "unreviewed", "results": records}, ensure_ascii=False), encoding="utf-8")
    print("Built:", ", ".join(sorted(rows)))
    print("Missing:", ", ".join(sorted(TARGETS - rows.keys())))
if __name__ == "__main__":
    main(sys.argv[1:])
