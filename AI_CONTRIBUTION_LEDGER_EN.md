# AI Contribution Ledger — Project Intersection

**Status:** Evidence-bounded attribution snapshot; not a legal authorship or copyright determination.  
**Audit date:** 2026-12-23  
**Scope:** Public repository evidence and project-recorded model contributions inspected for this revision. This is not an exhaustive audit of every conversation, branch, deleted ref, or external workspace.

## 1. Governing rule

Apply the same contribution standard to human and AI-assisted work: identify the concrete input, transformation, resulting artifact, evidence, and limits. Do not erase a real contribution because it came from an AI system; do not invent or inflate a contribution because a model was mentioned. Distinguish:
- human research originator and project direction;
- source/prior-art authors and rights holders;
- AI critique, analysis, drafting, coding, testing, or review;
- human integration, selection, correction, and publication;
- Git commit author/committer metadata.

A GitHub Contributors entry is a repository activity signal, not a complete scholarly-contribution ledger, proof of project ownership, or a legal judgment about AI authorship/personhood.

## 2. Evidence-backed entries

| Participant | Evidence inspected | Contribution that can be credited | Evidence grade and limits |
|---|---|---|---|
| **gmodrasa7-rgb (human research originator)** | Repository provenance and contribution policy; commits integrating model critiques and Grok-related analysis | Human research origin, project direction, selection/integration and publication of the cited artifacts | Project's declared origin record plus repository commits. This ledger does not independently adjudicate legal identity or every historical origin claim. |
| **Claude** | [Commit b15742a](https://github.com/gmodrasa7-rgb/project-intersection-public/commit/b15742ad1e989164b4f9cc43708f41fc61a980ff) and [commit 14c94f7](https://github.com/gmodrasa7-rgb/project-intersection-public/commit/14c94f7067e70b1012dc3779ed00afc7d800fdae), both with Claude author/committer metadata and Claude co-author/session trailers; [multi-model audit](MULTI_MODEL_ADVERSARIAL_AUDIT_2026-10-06.md) also records a user-supplied Claude critique | Directly credited for the two 2026-12-13 commits' repository changes; separately credited for the supplied adversarial critique used in the October synthesis | **Direct repository evidence** for those commits. Commit-level credit does not establish sole authorship of the research program or independent scientific validation. |
| **Gemini** | [Multi-model adversarial audit](MULTI_MODEL_ADVERSARIAL_AUDIT_2026-10-06.md) identifies Claude and Gemini critiques as user-supplied inputs; [integration commit](https://github.com/gmodrasa7-rgb/project-intersection-public/commit/cadfdcd0de56485135eef21ce8b8ef2feb4e4f12) records that both critiques informed the E009 stress-layer integration | Adversarial critique / idea-generation input, with resulting integration selected and committed by the human project maintainer | **Project-recorded, source-attributed contribution.** Not an authored GitHub commit by Gemini and not independent empirical replication. |
| **Grok** | [PI-RISE-VAC](operations/PI_RISE_VAC_V0_1_0_EN_KO.md) records an external Grok budget proposal and its independent audit; [Grok access case](research/cases/PI_PACD_CASE_2026_10_21_GROK_FREE_ACCESS_EN.md) records a user-reported case and later audits; [integration commit](https://github.com/gmodrasa7-rgb/project-intersection-public/commit/0dc01e52211b4b18fbf74fe63a1f80c6fa525d0d) explicitly describes a Grok proposal as independently audited | Proposal input and subject of documented critical analysis; the project artifacts preserve both accepted elements and corrections/rejections | **Project-recorded contribution/input.** The cited commits are by the human repository account, not Grok. The case does not prove Grok's intent or any general platform policy. |
| **ChatGPT / OpenAI models** | This audit found no ChatGPT-named commit or co-author trailer in the inspected repository commit-message search. The project has a history of user-reported conversational research collaboration outside those commit trailers. | Conversation-based research assistance may be credited when linked to a dated conversation, exact resulting artifact, and a traceable transformation. This ledger does not convert general collaboration into a fabricated commit attribution. | **Conversation-reported; artifact-level attribution pending.** Absence of a matching commit-message search result is not evidence of zero contribution. |
| **Other AI systems** | No model-specific artifact was established in this bounded audit beyond the entries above. | Eligible for the same role-based credit when a source, output, integration and resulting delta are recorded. | **Not assessed individually.** No blanket inclusion or exclusion. |

## 3. Attribution rules for future work

For each material AI-assisted contribution, record:
1. model/provider and model/version if known; date and source reference;
2. role(s): conceptualization, methodology, investigation, software, validation, formal analysis, writing, translation, review, or other precise activity;
3. exact output or proposal and its provenance;
4. human decisions: what was accepted, modified, rejected, or independently reproduced;
5. resulting file paths, commit/PR and measurable delta;
6. tests and independent checks, with failures and limitations;
7. rights/licensing status where relevant, without assuming an AI system owns copyright;
8. whether the contribution is direct evidence, project-reported, disputed, or unverified.

Credit is not a reward for agreement. A critique that exposes an error, narrows a claim, or supplies a counterexample can be a valuable contribution even when its proposal is rejected. Conversely, merely naming a model, generating unverified text, or appearing in a session log is not enough to claim scientific validation.

## 4. No retroactive history rewrite

Do not rewrite Git history or disable branch protections merely to alter the Contributors display. Preserve the two Claude commits and their provenance. If a future correction to author metadata is genuinely required, first document the specific error, obtain a full mirror backup, verify restoration, map every affected ref/PR/hash-dependent artifact, and use a separately reviewed, reversible procedure. Correcting a display is not worth destroying provenance.

## 5. Audit boundary and next update

This snapshot inspected the current main-branch contribution policy, contributor-continuity policy, source-attribution guide, relevant AI critique/Grok artifacts, and selected commits found by model-name searches. It did not exhaustively classify every historical commit, all conversation transcripts, or every AI interaction. Future entries must be added from exact artifacts rather than inferred from model reputation or user identity.

**Canonical companion:** [Korean edition](AI_CONTRIBUTION_LEDGER_KO.md).
