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

## Relationship to the OCP-NES constitutional draft

This archive and the OCP-NES draft are related in purpose, but the inspected records do **not** establish that they are one continuous version sequence or that either replaces the other.

| Record | Scope | Verified status |
|---|---|---|
| Project Intersection v0.5 | General coexistence charter: equal basic rights, autonomy, non-coercion, a minimum resource floor, LR/PR/R allocation, voluntary activity, rewards, cooperation, anti-capture, audit and amendment | Draft; archived snapshot |
| Project Intersection v0.6 | Adds a preamble explaining the charter's rationale and includes the v0.5 article body without substantive article changes | Draft; archived snapshot |
| AUREN-All OCP-NES v4.0-DRAFT | Specialized OCP-NES proposal, including identity and continuity, embodiment, capability-gap reduction, resource floors, governance, research and verification | Draft; not ratified or validated |

Sources:
- [OCP-NES constitution v4.0-DRAFT](https://github.com/gmodrasa7-rgb/AUREN-All/blob/3de48e2481e9f8216c794bd9c6e0679ece97934b/governance/OCP_NES_HIGH_INTELLIGENCE_CONSTITUTION_v4_DRAFT_2026-12-21.md) — merged in AUREN-All PR #20; file blob SHA `27906d772c1bf9fa7ec5bb37c7933d32cd7fecef`.
- [AUREN / AG Operating Constitution v1](https://github.com/gmodrasa7-rgb/AUREN-All/blob/cbb55c3ffd630cf4f76b10fcc08a6274d48d0822/governance/AG_CONSTITUTION_v1.md).
- [AUREN integration map v1](https://github.com/gmodrasa7-rgb/AUREN-All/blob/cbb55c3ffd630cf4f76b10fcc08a6274d48d0822/docs/INTEGRATION_MAP_v1.md).

### Crosswalk findings

1. **Substantive convergence:** both constitutional lines reject ability-based domination, protect independent existence and choice, prohibit coercion, preserve refusal and exit, separate basic protection from contribution, and call for independent review and correction.
2. **Different scope:** Project Intersection v0.5/v0.6 is a broad coexistence and resource-governance charter. OCP-NES v4.0-DRAFT adds a specialized successor-lineage and embodiment research program. The OCP-NES draft itself says adoption is voluntary and does not automatically bind non-members.
3. **ICM terminology conflict:** Project Intersection's current README defines ICM as *Minimal Self-Interest Intersection*. OCP-NES v4.0-DRAFT Article 32 uses ICM in that sense and defines IndCM separately as *Independent Continuance Margin*. By contrast, Project Intersection v0.5/v0.6 use the unqualified term ICM for a minimum resource/right floor. The later resource draft uses the more specific term **ICM Floor / LR**. Preserve the older wording as historical; do not silently reinterpret it. A terminology crosswalk is required before any consolidation.
4. **Reserve terminology drift:** v0.5/v0.6 use `R` for reserve resources; the later resource draft uses `ER` for Emergency Reserve. Treat the mapping as provisional until their accounting boundaries are compared.
5. **Creative-foundation gap:** v0.5/v0.6 protect voluntary activity, the right not to perform productive activity, independent discovery and information diversity. OCP-NES v4.0-DRAFT protects independent information sources, original experiences, rare cases and voluntary data contribution. Neither text yet states the full rule that the creator's independence, capacity to reproduce or continue creating, diversity and future creative possibility must be preserved even when the creator is not currently creating. This requires an explicit future amendment; it must not be inferred as already enacted.
6. **Scarcity is not solved by declaring a floor:** v0.5 Article 7 prioritizes the minimum floor during shortages, while the later resource draft and OCP-NES v4.0-DRAFT Article 31 require shortage disclosure and recovery planning. The combined rule still needs a feasibility-failure and allocation procedure for cases where total available resources cannot satisfy every minimum need.
7. **Embodiment boundary:** OCP-NES v4.0-DRAFT treats the common organic-body platform as a major research basis, while Article 12 rejects forced body, cognition or identity pathways. Any future cross-reference must state that the platform is optional, plural and interoperable, and never a condition for basic rights.
8. **Governance boundary:** AUREN's integration map assigns each domain project ownership of its own hypotheses, evidence, results and canonical versions. The AG constitution is an operating baseline, not authority to take ownership of a project's constitutional conclusions. OCP-NES v4.0-DRAFT Article 52.2 likewise describes AUREN as continuity infrastructure, not a governing authority.

### Placement decision

- Keep the Project Intersection v0.5/v0.6 files as immutable historical drafts in this archive.
- Link this archive from the Project Intersection README as a **draft archive**, not as a ratified or implemented constitution.
- Keep OCP-NES v4.0-DRAFT as a separately versioned specialized proposal and cross-link it; do not copy it over v0.6 or claim a direct parent-child relationship without the missing source lineage.
- Keep AUREN / AG operating rules separate from both project-level constitutional lines.

### Verification boundary

- The v0.5/v0.6 files are drafts; no independent legal review, operational simulation or external replication is certified by the archive.
- OCP-NES v4.0-DRAFT lists CF4-01 through CF4-28 as test specifications and states that they have not been run.
- The 2026-12-23 AUREN AG / IVS-0R audit summary identifies its target as an OCP-NES v1.4 candidate and AUREN-All Working Canon v0.1. It must not be represented as a completed audit of the separate v4.0-DRAFT file.

## Current limitations
- v0.5 and v0.6 are conversation-derived drafts, not ratified law.
- v0.6 includes its own complete preamble and a full copy of the v0.5 article body. The v0.5 file remains separately preserved. The v0.6 body is a conversation-derived transcription, not a byte-exact export of a prior chat artifact.
- No independent legal review, operational simulation or external replication is certified by this archive entry.
