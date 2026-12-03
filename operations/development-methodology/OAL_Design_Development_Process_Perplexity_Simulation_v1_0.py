"""Perplexity | OAL development method simulation | v1.0 | 2026-12-02.
Synthetic event histories; no network or multi-agent execution.
Run with Python 3; writes JSON and CSV beside this script.
"""
from pathlib import Path
import json, csv

def event(kind, qty=0, unit=None):
    return {"kind":kind,"qty":qty,"unit":unit}

def fixture(events, authorized=True, requested=2):
    return {"authorized":authorized,"requested":requested,"events":events}

D=lambda unit,qty=1:event("delivery",qty,unit)
R=lambda qty=2:event("receipt",qty)
CASES=[
 ("T01_valid",fixture([D("a"),D("b"),R()]),True),
 ("T02_premature_receipt",fixture([R(),D("a"),D("b")]),False),
 ("T03_insufficient",fixture([D("a"),R()]),False),
 ("T04_duplicate_unit",fixture([D("a"),D("a"),R()]),False),
 ("T05_unauthorized",fixture([D("a"),D("b"),R()],False),False),
 ("T06_receipt_quantity",fixture([D("a"),D("b"),R(1)]),False),
 ("T07_valid_reordered_units",fixture([D("b"),D("a"),R()]),True),
 ("T08_no_receipt",fixture([D("a"),D("b")]),False),
 ("T09_negative_delivery",fixture([D("a",-1),D("b",3),R()]),False),
 ("T10_unknown_event",fixture([D("a"),D("b"),event("rewrite"),R()]),False),
 ("T11_duplicate_receipt",fixture([D("a"),D("b"),R(),R()]),False),
 ("T12_boolean_quantity",fixture([D("a",True),D("b",True),R()]),False),
]

def final_state_only(f):
    return sum(e.get("qty",0) for e in f["events"] if e.get("kind")=="delivery")>=f["requested"] and any(e.get("kind")=="receipt" for e in f["events"])

def ordered_totals(f):
    if f.get("authorized") is not True: return False
    total=0; receipts=0
    for e in f["events"]:
        if e["kind"]=="delivery":
            if e["qty"]<=0:return False
            total+=e["qty"]
        elif e["kind"]=="receipt":
            if total!=f["requested"] or e["qty"]!=f["requested"]:return False
            receipts+=1
    return total==f["requested"] and receipts==1

def typed_history(f):
    if f.get("authorized") is not True or type(f.get("requested")) is not int or f["requested"]<=0:return False
    units=set(); receipted=False
    for e in f["events"]:
        if type(e) is not dict or set(e)!={"kind","qty","unit"}:return False
        kind,q,u=e["kind"],e["qty"],e["unit"]
        if type(q) is not int:return False
        if kind=="delivery":
            if receipted or q!=1 or type(u) is not str or not u.strip() or u in units:return False
            units.add(u)
        elif kind=="receipt":
            if receipted or u is not None or q!=f["requested"] or len(units)!=q:return False
            receipted=True
        else:return False
    return receipted and len(units)==f["requested"]

def run():
    validators={"A_final_state":final_state_only,"B_ordered_totals":ordered_totals,"C_typed_history":typed_history}
    rows=[]
    for case,f,expected in CASES:
        for name,validator in validators.items():
            actual=validator(f)
            rows.append({"case":case,"candidate":name,"expected_accept":expected,"actual_accept":actual,"correct":actual==expected})
    summary={name:{"correct":sum(r["correct"] for r in rows if r["candidate"]==name),"total":len(CASES),"false_accepts":[r["case"] for r in rows if r["candidate"]==name and r["actual_accept"] and not r["expected_accept"]],"false_rejects":[r["case"] for r in rows if r["candidate"]==name and not r["actual_accept"] and r["expected_accept"]]} for name in validators}
    controls={"always_accept_rejected":not all(True==expected for _,_,expected in CASES),"always_reject_rejected":not all(False==expected for _,_,expected in CASES)}
    forged=fixture([D("a"),D("b"),R()]); forged["source_claim"]="Externally fabricated; claimed authorization is false in the hypothetical outside world"
    residual={"scenario":"forged_but_internally_consistent_history","candidate_C_accepts":typed_history(forged),"interpretation":"Local consistency is not authenticated occurrence or external authorization. The input authority flag and history are trusted assumptions."}
    initial=[r for r in rows if r["case"]=="T01_valid"]
    result={"simulation":"OAL-DDP-PPLX-SIM-001","version":"1.0","date":"2026-12-02","inputs":[{"case":c,"fixture":f,"expected_accept":e} for c,f,e in CASES],"initial_smoke_test":initial,"rows":rows,"summary":summary,"evaluator_controls":controls,"residual":residual,"limitations":["Single-author constructed implementations and test suite","No independent AI agents or human reviewers executed","One-unit deliveries and append-only in-memory history stipulated","No authentication, timestamps, durable storage, concurrency, revocation or external resources tested","Synthetic controls do not establish comparative methodology effectiveness"]}
    dest=Path(__file__).parent
    (dest/"simulation_results.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
    with (dest/"simulation_results.csv").open("w",newline="",encoding="utf-8") as fp:
        w=csv.DictWriter(fp,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    return result
if __name__=="__main__":run()
