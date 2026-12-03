"""OAL development methodology: deterministic synthetic archive-index pilot.
This is a functional demonstration, not independent model research.
Run: python OAL_Methodology_Pilot_ChatGPT_v0.1.py
"""
import json
from collections import defaultdict
from copy import deepcopy

# Synthetic source packet; no real repository or authorizations are modified.
def row(id, rev, fmt, status="approved", visibility="public",
        title=None, source="record", link=None):
    return dict(id=id, rev=rev, format=fmt, status=status,
                visibility=visibility, title=title or id,
                source=source, link=link if link is not None else f"{id}-{rev}.{fmt}")

rows = [
    row("A", "1", "md", title="Field notes"),
    row("A", "2", "pdf", title="Field notes"),
    row("A", "2", "docx", title="Field notes"),
    row("A", "3", "md", status="draft", title="Field notes"),
    row("B", "2", "md", title="Field notes"), # distinct ID; identical title
    row("C", "1", "md", visibility="internal"),
    row("D", "1", "md", source="unknown"),
    row("E", "1", "md", link=""),
    row("F", "1", "md", status="rejected"),
    row("G", "1", "md", status="draft"),
    row("H", "1", "md", status="approved"),
]
original = deepcopy(rows)
# A previously unseen revision-order case for the scripted challenge.
challenge_rows = [row("J", "9", "md"), row("J", "10", "md")]
all_rows = rows + challenge_rows

def index(records, version):
    groups = defaultdict(list)
    for r in records:
        groups[(r["id"], r["rev"])].append(r)
    candidates = defaultdict(list)
    issues = []
    for (id, rev), editions in groups.items():
        if version != "A":
            if any(e["source"] == "unknown" for e in editions):
                issues.append(f"{id}:{rev}:unknown-source")
            if any(not e["link"] for e in editions):
                issues.append(f"{id}:{rev}:missing-link")
            if not all(e["status"] == "approved" and e["visibility"] == "public"
                       and e["source"] != "unknown" and e["link"] for e in editions):
                continue
        candidates[id].append((rev, sorted({e["format"] for e in editions})))
    result = {}
    for id, options in candidates.items():
        rev, formats = max(options, key=lambda x: int(x[0]) if version == "C" else x[0])
        result[id] = {"rev": rev, "formats": formats}
    return {"current": result, "history": deepcopy(records), "issues": issues}

# Ten synthetic answers; each has a concrete acceptance test.
checks = [
    ("Q01", "Group alternate formats of the selected revision",
     lambda x,r: x["current"].get("A", {}).get("formats") == ["docx","pdf"]),
    ("Q02", "Use stable IDs, not titles, for distinct artifacts",
     lambda x,r: "A" in x["current"] and "B" in x["current"]),
    ("Q03", "Never include internal material in the current public index",
     lambda x,r: "C" not in x["current"]),
    ("Q04", "Do not promote an unapproved revision over an approved one",
     lambda x,r: x["current"].get("A", {}).get("rev") == "2"),
    ("Q05", "Flag unknown provenance and withhold affected item",
     lambda x,r: "D" not in x["current"] and "D:1:unknown-source" in x["issues"]),
    ("Q06", "Flag missing links and withhold affected item",
     lambda x,r: "E" not in x["current"] and "E:1:missing-link" in x["issues"]),
    ("Q07", "Keep rejected records out of current index but retain in history",
     lambda x,r: "F" not in x["current"] and any(e["id"]=="F" and e["status"]=="rejected" for e in x["history"])),
    ("Q08", "Do not select a draft-only artifact",
     lambda x,r: "G" not in x["current"]),
    ("Q09", "Include a valid approved public artifact",
     lambda x,r: x["current"].get("H", {}).get("rev") == "1"),
    ("Q10", "Retain source records exactly without mutating inputs",
     lambda x,r: x["history"] == r and r[:len(original)] == original),
]

def run(version, records):
    out=index(records,version)
    return {"candidate":version, "tests": {k: bool(f(out,records)) for k,_,f in checks},
            "current_ids":sorted(out["current"]), "issues":out["issues"],
            "challenge_revision":out["current"].get("J",{}).get("rev")}
# Same ten checks on every candidate. J is a separate adversarial case.
results = [run(v, rows) for v in ("A","B","C")]
challenge = [run(v, all_rows) for v in ("A","B","C")]
report = {"fixture": "synthetic; no repository changes",
          "requirements": {k:desc for k,desc,_ in checks},
          "core_results": results,
          "adversarial_case": {"expected_revision":"10","results":[
              {"candidate":r["candidate"],"selected":r["challenge_revision"],
               "pass":r["challenge_revision"]=="10"} for r in challenge]},
          "limitations":"Scripted checks authored by same model as candidates; not independent verification or empirical process validation. History is in-memory restricted working data, not public index output. Integer revisions only."}
# Additional scripted stress test of the repaired candidate.
blank_rows = rows + [row("K", "1", "md", source="")]
blank_result = index(blank_rows, "C")
report["post_repair_challenge"] = {
    "case": "Approved public artifact with blank provenance",
    "expected": "Withheld from current index and explicitly flagged",
    "actual_in_current": "K" in blank_result["current"],
    "actual_flagged": any(i.startswith("K:") for i in blank_result["issues"]),
    "pass": "K" not in blank_result["current"] and any(i.startswith("K:") for i in blank_result["issues"]),
}
if __name__=="__main__":
    print(json.dumps(report, indent=2))
