#!/usr/bin/env python3
"""OAL-PROC-CLAUDE-SIM-001: retrospective replay of the Mule record.
Question: would a premise register plus an 'attack the core' rule have flagged
the death-classification gap BEFORE the first research round?
Inputs: text conversions of repository files (path given as argv[1]).
Method is deliberately crude (keyword presence). See limitations in the report."""
import re, sys, json, os
D = sys.argv[1]
R1 = {  # first-round independent reports
 "ChatGPT":"The_Mule_Independent_Research_Report_ChatGPT_v1.0.txt",
 "Claude":"The_Mule_Independent_Research_Report_Claude_v1.0.txt",
 "Copilot":"Download The Mule Independent Research Report - Microsoft 365 Copilot v1.0.txt",
 "Gemini":"The Mule — Independent Research Report (Google Gemini v1.0).txt",
 "Grok":"The_Mule_Independent_Research_Report_Grok_v1.0.txt",
 "Perplexity":"The_Mule_Perplexity_Independent_Research_Report_v1.0.txt"}
R2 = {  # adversarial-round reports
 "ChatGPT":"The_Mule_ChatGPT_Adversarial_Report_v1.0.txt",
 "Claude":"The_Mule_Independent_Adversarial_Research_Review_Claude_v1.0.txt",
 "Copilot":"THE MULE adversarial research review COPILOT.txt",
 "Gemini":"The Mule — Adversarial Research Report (Google Gemini v1.0).txt",
 "Grok":"The_Mule_Adversarial_Research_Review_Grok_v1.0.txt",
 "Perplexity":"The_Mule_Perplexity_Adversarial_Research_Report_v1.0.txt"}
DOSS = ["The_Mule_Initial_Concept_Development_Dossier_v1.0_DRAFT.txt",
        "The_Mule_Scenario_Concept_Dossier_v1.0.txt"]
# premise: (mention regex found in dossiers, institutional-test regex found in reports)
P = {
 "P1 Death closed as routine":
   (r"routine|misclassif|addiction-related|written off|dismiss",
    r"coroner|autopsy|toxicolog|death certificate|27491|medical examiner|manner of death|death investigation"),
 "P2 Federal delay of local protection":
   (r"federal|jurisdiction|delay",
    r"101040|FEMA|Stafford|controlled delivery|unified command|quarantine|health officer"),
 "P3 Robot category mechanic":
   (r"robot|blue|green|palm",
    r"presumptive|field test|automation bias|human factors|instrument"),
 "P4 Adversary predicts detective":
   (r"OSINT|profil|predict|habit",
    r"Salganik|predictab|public record|forecast"),
 "P5 Succession of carriers":
   (r"succession|successor|activate",
    r"succession|multi-carrier|organized crime|traces|logistics"),
 "P6 Homicide detective owns case":
   (r"homicide detective|detective",
    r"deputy coroner|overdose response|who would own|jurisdiction of the case|assigned to"),
 "P7 Medical info reaches detective":
   (r"records|medical|hospital|clinician",
    r"HIPAA|42 CFR|privacy|Part 2|disclos"),
}
# v1 revisions made AFTER inspecting v0 hits (documented in the report):
# P1: bare "toxicolog" matched clinical toxicology of living responders, not death classification.
# P7: "disclos" and "privacy" matched source-access disclosures, not medical-information law.
V1 = dict(P)
V1["P1 Death closed as routine"] = (P["P1 Death closed as routine"][0],
    r"coroner|autopsy|death certificate|27491|medical examiner|manner of death|death investigation|postmortem|post-mortem")
V1["P7 Medical info reaches detective"] = (P["P7 Medical info reaches detective"][0],
    r"HIPAA|42 CFR|Part 2|protected health|medical privacy|health information|CMIA")
VARIANT = sys.argv[3] if len(sys.argv)>3 else "v0"
if VARIANT=="v1": P = V1
def rd(f):
    with open(os.path.join(D,f),encoding="utf-8",errors="ignore") as h: return h.read()
doss = " ".join(rd(f) for f in DOSS)
exsum = doss[:9000]  # executive-summary region of both dossiers proxy: first 9k chars each
exsum = rd(DOSS[0])[:6000] + rd(DOSS[1])[:6000]
out = {"premises":{}, "notes":[
 "Keyword presence only; counts are crude proxies.",
 "Round 1 = six independent reports; Round 2 = six adversarial reports."]}
for k,(m,t) in P.items():
    cen_all = len(re.findall(m, doss, re.I))
    cen_ex  = len(re.findall(m, exsum, re.I))
    r1 = {a: len(re.findall(t, rd(f), re.I)) for a,f in R1.items()}
    r2 = {a: len(re.findall(t, rd(f), re.I)) for a,f in R2.items()}
    out["premises"][k] = {
      "dossier_mentions": cen_all, "exec_region_mentions": cen_ex,
      "round1_hits": r1, "round1_reports_with_any": sum(1 for v in r1.values() if v>0),
      "round1_total": sum(r1.values()),
      "round2_hits": r2, "round2_reports_with_any": sum(1 for v in r2.values() if v>0),
      "round2_total": sum(r2.values())}
# Rule under test: flag premises that are central to the dossier but thinly tested in a
# round. Flag = exec_region_mentions >= median AND round1_total below median of round1_totals.
ex = sorted(v["exec_region_mentions"] for v in out["premises"].values())
r1t = sorted(v["round1_total"] for v in out["premises"].values())
med = lambda xs: xs[len(xs)//2]
for k,v in out["premises"].items():
    v["flag_attack_core"] = (v["exec_region_mentions"]>=med(ex)) and (v["round1_total"]<=med(r1t))
out["thresholds"]={"exec_median":med(ex),"round1_total_median":med(r1t)}
json.dump(out, open(sys.argv[2],"w"), indent=1)
print(json.dumps({k:{"dossier":v["dossier_mentions"],"exec":v["exec_region_mentions"],
  "R1_reports":v["round1_reports_with_any"],"R1_hits":v["round1_total"],
  "R2_reports":v["round2_reports_with_any"],"R2_hits":v["round2_total"],
  "FLAG":v["flag_attack_core"]} for k,v in out["premises"].items()},indent=1))
print(out["thresholds"])
