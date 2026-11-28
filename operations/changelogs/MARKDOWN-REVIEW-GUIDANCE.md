# Markdown review guidance

## Priority order

1. **Governance and decisions.** Start with the contributor changelogs and their lineage, the [decision and open-question register](../../operations/decisions/DECISION-AND-OPEN-QUESTION-REGISTER_v0.1.md), the [documentation governance standard](../../operations/governance/OAL_Documentation_Governance_Standard.md), and the [ONESTAMP review index](ONESTAMP-REVIEW-INDEX.md). Use existing Markdown where it supplies the review material. A checked Markdown companion for the Word-only v3.1 changelog is the next conversion candidate for a full passage comparison.
2. **Active research.** Prefer one checked review edition per document family when an original is difficult to search or cite. Start with the source records cited in the [matrix](RECONCILIATION-MATRIX.md). Existing examples include [SLIAP](../../research/sliap/sliap_independent_research_deliverable_word_docx_github_compatible_edition.md) and the [Omnicellular Phase 4 dossier](../../research/omnicellular/omnicellular_phase_4_control_gemini_gen_1r_remediation_dossier_docx_md_source.md). The [Truthspeaker stewardship doctrine](../../reference/t/Truthspeaker_Stewardship_Doctrine_2026-09-22_v1.0.pdf) is a candidate if the team needs a searchable companion for its review.
3. **Selected historical and visual works.** Convert only when there is a specific review need. Preserve Word and PDF originals, including distinct editions and visual or signed material. One Markdown companion can serve matching Word and PDF editions after checking their relationship. Use a separate companion where their contents materially differ.
4. **Search-only material.** Use a clearly labeled extraction if the goal is discovery. Keep private and restricted sources in their permitted publication scope.

## Record provenance on new companions

```yaml
document_role: markdown-review-edition
source_path: path/to/original.docx
source_revision: source version or commit
source_sha256: hash of original bytes
derived_by: contributor or tool
conversion_method: method used
conversion_date: YYYY-MM-DD
fidelity_notes: omitted diagrams, tables, annotations, or layout differences
review_status: pending
```

Use **authoritative Markdown source** where Markdown is the maintained original, **Markdown review edition** after human or contributor comparison, **Markdown extraction** for unverified conversion, and **search representation** for partial text. Authority follows the documented source and review state. Preserve originals and report meaningful discrepancies before treating any derivative as equivalent.
