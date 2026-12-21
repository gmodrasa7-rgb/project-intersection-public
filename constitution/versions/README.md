# Constitution Version Archive
<!-- PI-LANGUAGE-EXEMPT: English-language archive ledger for append-only constitution version snapshots; Korean edition not yet prepared. -->
**Repository:** Project Intersection (public)
**Path:** `constitution/versions/`
**Policy:** Append-only historical snapshots. Never overwrite a released version file.

## Version ledger
| Version | Date | Status | Change | Snapshot |
|---|---|---|---|---|
| v0.5 | 2026-12-21 | Draft | Rights, freedom, ICM, LR/PR/R, resource allocation, voluntary activity, rewards, global resources, common prosperity, anti-capture, audit and revision clauses | [v0.5.md](v0.5.md) |
| v0.6 | 2026-12-21 | Draft | Adds a constitutional preamble explaining why the constitution must exist and operate; carries forward v0.5 articles without substantive amendment | [v0.6.md](v0.6.md) |

## Preservation and anti-distortion rules
1. Each version is a separate immutable snapshot. Corrections require a new version; never silently rewrite a prior snapshot.
2. Every new version must record its parent version, date, status, exact change summary, rationale, evidence, unresolved questions and review state.
3. Preserve both favorable and unfavorable evidence, failed experiments, objections, dissenting interpretations and superseded hypotheses.
4. Distinguish normative commitments, empirical claims, hypotheses, implementation proposals and unknowns.
5. Never describe a draft as ratified, legally binding, implemented or experimentally validated unless the corresponding process and evidence exist.
6. Keep the Git commit SHA and file blob SHA for each snapshot in the repository history. A version number alone is not proof of chronology or authorship.
7. If a later finding changes a claim, add a correction record linking the affected versions and dependent clauses. Do not erase the earlier claim.
8. Maintain a separate change log with: version, parent, changed clauses, reason, evidence references, independent reviewer, test status, rollback path and unresolved issues.
9. Preserve original wording where feasible. If transcription or reconstruction is necessary, mark it explicitly and do not claim byte-exact identity with a prior chat artifact.
10. Public release must exclude personal data, private conversation excerpts not approved for release, credentials and unrelated sensitive material.

## Current limitations
- v0.5 and v0.6 are conversation-derived drafts, not ratified law.
- v0.6 includes its own complete preamble and a full copy of the v0.5 article body. The v0.5 file remains separately preserved. The v0.6 body is a conversation-derived transcription, not a byte-exact export of a prior chat artifact.
- No independent legal review, operational simulation or external replication is certified by this archive entry.
