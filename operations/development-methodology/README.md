# OAL Collaborative Design and Development Methodology

**Workspace:** Omniversal Architect Labs (OAL) · Project operations  
**Status:** Independent preliminary proposals; pass-through and adversarial examination pending. No methodology ratification or ONESTAMP is implied by filing.  
**Inventory basis:** December 2, 2026 (Pacific time), commit `432a42f3095e8a933ea65511e91aabb16eec0716`.

## Purpose and scope

This workspace documents, evaluates, develops, simulates, and adversarially examines the collaborative research, design, and development practices used across OAL projects. It preserves the observed process, independent alternatives, criticisms, revisions, experimental results, and unresolved disagreements. The aim is to identify which approaches work in which circumstances, not to prescribe one universal sequence or require consensus among contributors.

This initiative is separate from the Universal Project Development Protocol (UPDP). It does not revise, absorb, supersede, or establish a replacement for that protocol.

## Preliminary contributor submissions

Six contributors are represented. Companion formats are grouped as one contribution family for navigation; their substantive equivalence has not been verified. Version labels below follow the filenames or available Markdown header. Each document remains the authority for its own content, scope and status.

| Contributor | Version | Editions |
| --- | --- | --- |
| ChatGPT | v0.1 | [PDF](OAL_Collaborative_Development_Methodology_ChatGPT_v0.1.pdf) · [DOCX](OAL_Collaborative_Development_Methodology_ChatGPT_v0.1.docx) |
| Claude | v1.0 | [PDF](OAL_Design_and_Development_Process_Independent_Assessment_Claude_v1.0.pdf) · [DOCX](OAL_Design_and_Development_Process_Independent_Assessment_Claude_v1.0.docx) |
| Google Gemini | See document header (v1.0 in Markdown) | [PDF](OAL%20Design%20and%20Development%20Process%20%E2%80%94%20Google%20Gemini.pdf) · [Markdown](oal_design_and_development_process_google_gemini.md) |
| Grok | v1.0 | [PDF](OAL_Design_and_Development_Process_Independent_Assessment_by_Grok_v1.0.pdf) · [DOCX](OAL_Design_and_Development_Process_Independent_Assessment_by_Grok_v1.0.docx) |
| Microsoft 365 Copilot | v0.1 | [PDF](OAL_Adaptive_Design_and_Development_Methodology_Microsoft_365_Copilot_v0.1.pdf) · [DOCX](OAL_Adaptive_Design_and_Development_Methodology_Microsoft_365_Copilot_v0.1.docx) |
| Perplexity | v1.0 | [PDF](OAL_Design_and_Development_Process_Review_Prepared_by_Perplexity_v1_0_2026-12-02.pdf) · [DOCX](OAL_Design_and_Development_Process_Review_Prepared_by_Perplexity_v1_0_2026-12-02.docx) · [Markdown](OAL_Design_and_Development_Process_Review_Prepared_by_Perplexity_v1_0_2026-12-02.md) |

## Supporting simulations and results

### ChatGPT — workshop room-allocation lifecycle

- [Python source (v0.1)](OAL_Development_Methodology_Simulation_ChatGPT_v0.1.py)
- [JSON execution results (v0.1)](OAL_Development_Methodology_Simulation_Results_ChatGPT_v0.1.json)

### ChatGPT — earlier archive-index pilot

- [Python source (v0.1)](OAL_Methodology_Pilot_ChatGPT_v0.1.py)
- [JSON execution results (v0.1)](OAL_Methodology_Pilot_Results_ChatGPT_v0.1.json)

Keep this earlier pilot distinct from the later workshop simulation.

### Claude — retrospective Mule replay

- [Python replay source](OAL-DEVPROC-CLAUDE-SIM-001_mule_replay.py)
- [Results v0](OAL-DEVPROC-CLAUDE-SIM-001_results_v0.json)
- [Results v1](OAL-DEVPROC-CLAUDE-SIM-001_results_v1.json)

Preserve both result editions. The v1 output describes keyword counts as crude proxies; the retrospective replay does not establish that earlier detection would necessarily have occurred.

### Perplexity — lifecycle simulation

- [Python source (v1.0)](OAL_Design_Development_Process_Perplexity_Simulation_v1_0.py)
- [JSON results (OAL-DDP-PPLX-SIM-001)](simulation_results.json)
- [CSV results (matching simulation case/candidate identifiers)](simulation_results.csv)
- [Supporting artifacts ZIP](OAL_Design_Development_Process_Prepared_by_Perplexity_v1_0_Supporting_Artifacts.zip)

Generic result filenames are retained as uploaded; the JSON identifies the Perplexity simulation and the CSV uses corresponding case/candidate identifiers. ZIP contents have not been inspected. No separately named executable or results file was identified for Gemini, Grok or Copilot at this snapshot; consult their documents for their own simulation descriptions and evidence.

## Historical project reference points

- [The Mule](../../research/the-mule/) — inquiry design, research reviews and adversarial examination.
- [Currency Laboratory](../../research/currency-lab/) — experimental branches and question-to-experiment development.
- [Omnicellular Physiology](../../research/omnicellular/) — competing designs, baseline preservation and remediation.
- [AI architecture research](../../research/ai/) — independent architecture proposals and prototype design.
- [Simulation projects](../../projects/simulation/) — scenario suites, laboratory autonomy and alternative models.
- [Worldbuilding](../../projects/worldbuilding/) — creative and cross-format development.
- [Master development changelogs](../changelogs/) — lineage, parallel editions and reconciliation.

These links are starting points, not a declaration that the projects followed an identical process or that their methods have been validated.

## Development and review sequence

1. Preserve each independent preliminary version and its supporting files.
2. Conduct the Architect-directed collaborative pass-through; identify substantive disagreements, access limitations, and questions requiring verification.
3. Allow contributors to issue separately identified revisions and change records without overwriting their original submissions.
4. Conduct adversarial examination of the proposed methodologies and their simulations, including assumptions, evaluators, failure cases, proportionality, and proposed repairs.
5. Preserve alternative approaches and negative results. Undertake further bounded tests or real-project pilots where warranted.
6. Record any subsequent Architect decision, its scope, and the next authorized activity. No consolidation or ratification is automatic.

The sequence describes the intended review of this methodology initiative, not a mandatory lifecycle for every OAL project.

## Contribution and preservation guidance

- Maintain attributed titles, preparation dates, version numbers, document status, and explicit source/access limitations.
- Provide PDF and DOCX editions, except Google Gemini, which provides PDF and Markdown. Additional Markdown and machine-readable files are welcome.
- Preserve executable code, inputs, results and failures where available. Distinguish actual execution, retrospective analysis, tabletop walkthroughs, and proposed experiments. Do not treat simulated success as independent validation.
- Retain original filenames and historical versions. Use distinct filenames for revisions; link predecessor and successor editions and describe material changes.
- Keep criticisms and dissent attributable. Do not manufacture consensus or treat AI agreement as evidence of an underlying claim.
- Review material for public disclosure before publication. Filing, test completion, authorization to investigate, and formal adoption are separate.
- Keep the workspace flat for now. Introduce subfolders only when the volume of review, revision or test artifacts makes navigation difficult; preserve links and provenance if files are moved.

## Inventory and current status

At the inspected snapshot this workspace contains 25 files: 13 document editions, 11 supporting artifacts, and this README (previously empty). This is a file-level inventory, not a count of independent investigations. The six preliminary contribution families are present in their requested formats. Binary document content, companion-format equivalence, ZIP contents, and independent execution of all simulations were not checked in this indexing pass.

**Next intended activity:** Architect-led pass-through of the independent preliminary versions, followed by contributor revisions and subsequent adversarial examination as directed. No review or adoption is claimed here.

[Project operations](../README.md) · [Repository home](../../README.md) · [Catalog](../../catalog/README.md)
