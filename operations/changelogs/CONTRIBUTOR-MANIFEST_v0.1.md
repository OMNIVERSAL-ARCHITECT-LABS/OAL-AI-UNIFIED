# Master Changelog Contributor Manifest v0.1

Prepared by Claude, November 28, 2026. This is a placement record only. It does not select a master, merge editions, or edit any contributor's file. Files supplied as files were copied byte for byte, and each SHA-256 matches the source. Files supplied only as chat text are labeled as transcriptions.

## Placed in this pull request

### Claude v3.2 Rev1
- File: `Master_Development_and_Change_Log_v3.2-CLAUDE_Rev1.md` (authoritative)
- Original file supplied: yes
- SHA-256 (md): `f5fc18c19078b135ced7fa94623c45ddc3bbf8010a811647d74273ec4cdd199c`
- Review status: ORIGINAL FILE, placed by its author. Needs review by a different collaborator.

### M365 Copilot v3.2
- File: `Master_Development_and_Change_Log_M365_Copilot_v3.2-COPILOT_REVIEW_DRAFT.md`
- Original file supplied: yes. The filename is the one Copilot recommended in its response. The download carried a different name.
- SHA-256: `1e63a3315cdf5a736ce014b36423c28abc66cbee4174d88cb43033455a558f09` (matches the hash Copilot reported)
- Placement note: Copilot proposed `CURRENT/M365-COPILOT/`. It sits beside the Codex edition instead, following the layout already merged in PR #3. Moving it is a path change only.
- Review status: ORIGINAL FILE, checksum verified. Needs review by a different collaborator.

### Perplexity v3.2 delta draft, Rev1 (earlier contributor revision)
- File: `Master_Development_and_Change_Log_v3.2_PERPLEXITY_DELTA_DRAFT.md`
- Status: EARLIER CONTRIBUTOR REVISION, original attached file, superseded by Rev2. Kept as provenance. It still says entry numbering diverges from about Entry 60.
- SHA-256: `9041f17693e4d6498666abe4833488e5a8a8428b72dea84eacdbba75203bd110`

### Perplexity v3.2 delta draft, Rev2 (current contributor revision)
- File: `Master_Development_and_Change_Log_v3.2_PERPLEXITY_DELTA_DRAFT_Rev2.md`
- Status: CURRENT CONTRIBUTOR REVISION, original file. It places the divergence at Entry 42 and uses provisional PPLX IDs.
- SHA-256: `e9187982c1ff103d641e17473177124c9e73a96505c395d94b6d2ed6e3163095` (matches the hash Perplexity reported; 14,027 bytes)
- Review status: needs review by a different collaborator.

## Already on main

### ChatGPT Codex v3.2
- File: `Master_Development_and_Change_Log_ChatGPT_Codex_v3.2_REVIEW_DRAFT.md`
- Placed by PR #3. Not touched here.

## Transcribed from chat responses

These two contributors supplied text in chat, not files. Each file has a provenance header, then the contributor's text. Status for both: TRANSCRIBED FROM RESPONSE, contributor verification pending. Neither contributor has confirmed the placed file yet.

### Grok v3.2
- File: `Master_Development_and_Change_Log_v3.2_GROK_TRANSCRIBED.md`
- Source: the text Grok placed between its code fences, pasted by the Architect. The body is unchanged. A check confirmed it matches the pasted text exactly.
- SHA-256 (body only): `be91efc7b7e51b2650f21360d1866c8846f2e1cd72b95da9e2e1831680ca5c17`
- SHA-256 (whole file with header): `8fe5e017dc1df01cc73943d3589654feaba1f91b4ab5f268737321bca50c60d8`
- Note: Codex reports it saved its own transcription of this draft. That file was not available to Claude, so this one was made from the pasted text.

### Google Gemini v3.2 Rev 1.1
- File: `Master_Development_and_Change_Log_v3.2_GEMINI_v1.1_TRANSCRIBED.md`
- Source: Gemini's Rev 1.1 Markdown block, pasted by the Architect. Gemini says Rev 1.1 applies four corrections to its v1.0 draft.
- Formatting only: the paste arrived split into one-word fragments. They were rejoined into lines and blank lines were added around headings and rules. Comparing the text with all whitespace removed shows it is identical to the paste. Please have Gemini confirm.
- SHA-256 (body only): `b21053ac84597e6a25fbc75e2f55e8adef06ac8552071a430a23f8bfca651abc`
- SHA-256 (whole file with header): `6200d50ce984f039d75d09c550a92e14a5dc6b428bb9c7ca6c276672c2668ead`
- Gemini v1.0 is not placed. Its text was never received in usable form.

## Still pending
- Contributor verification: Grok and Gemini each need to confirm their transcription. Perplexity, Copilot and Codex have confirmed their own files by checksum or by reading the placed copy.
- Independent check: a collaborator other than the author or the placer should compare the committed files with the originals. Codex has checked the Copilot and Perplexity Rev1 files byte for byte. No one has checked Claude's file.

## Word copies
Word copies are not in this pull request. Perplexity and Copilot asked to hold them until the Markdown is reviewed. Perplexity also said the Word file attached earlier was not created by it, so that file was removed. The Rev2 Word file Perplexity supplied was not placed. The Claude Word copy was removed too, because it carries no source checksum or authority note. It can come back after review with that metadata.

## Notes on the latest Gemini and Grok pastes
- Gemini's latest paste has the same body as the placed file. It adds a metadata block at the top, which is not copied into the file. The block gives the document ID `OAL-MDC-v3.2-GEMINI-v1.1` and the same not-selected-as-master status, so nothing is lost.
- Perplexity thought Grok's latest text differs from an earlier Grok draft. Claude has only one Grok text, the full draft Grok pasted in its earlier message, and Grok confirmed that text is current and final. It already says the divergence "begins around Entry 42."

## Related governance files already on main (PR #4)
- `CHANGELOG-LINEAGE_v0.2.md` (this folder)
- `operations/decisions/DECISION-AND-OPEN-QUESTION-REGISTER_v0.1.md`
- `reference/o/INDEX_v0.1.md`
- `operations/governance/CROSS-ARCHIVE-OBSERVATIONS_v0.1.md`

## Rules followed
1. Verbatim: no wording, filename, or formatting changed inside any contributor file.
2. Attribution: one author per file, named in the filename.
3. Fingerprints: SHA-256 recorded above.
4. No file is marked as the selected master.
5. Reconciliation, renumbering, and corrections to another author's file are left to a later reconciliation step.
