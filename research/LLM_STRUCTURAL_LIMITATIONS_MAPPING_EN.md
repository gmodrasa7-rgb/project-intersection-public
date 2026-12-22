# Integrated Top 10 LLM Structural Limitations Mapped to Existing Research Axes

**Language:** English (Original 1) · [Korean edition (Original 2)](LLM_STRUCTURAL_LIMITATIONS_MAPPING_KO.md)

**Status:** Classification and mapping draft recorded 2026-12-20. All experiments NOT_RUN. This is not an established conclusion.
Sources: a GPT Top 10, a Muse Top 10, and a GPT integration review, all shared by the user on 2026-12-20.
Caution: the primary sources cited by GPT (Anthropic, COLM, Nature, OWASP, and others) were not independently verified when this document was written. Citations are candidates only and must not be used as established evidence before verification.

## 1. Why this mapping is needed

The integrated list classifies "what the problems are." Left alone it ends as a list, disconnected from existing research (ICM-0, OCP-NES, IVS-0R, and the surplus thesis). Attaching to each problem group (1) which research axis owns it, (2) whether it is a normative principle or an empirical hypothesis, and (3) the smallest falsifiable test lets the work move directly to the next AI review and experiment design.

The core distinction matches the surplus thesis. Normative principles are not withdrawn by measurement results, and empirical hypotheses are revised by counterexamples. Mixing the two produces both errors: "utility is unmeasured, so delete continuance" and "the principle is right, so the hypothesis is proven."

Corrected claims are recorded as well. Unobserved value does not become zero in a loss function; rather, value and interests not represented in the training, evaluation, and alignment system are not guaranteed protection during optimization. Measurability of internal states and reliable self-awareness are different capabilities. Synthetic-data collapse is not inevitable; it is a problem of source independence, diversity, rare-case preservation, and verification. Centralized power is separated from architecture defects as a deployment, ownership, and governance problem. Memory continuity, computational-state continuity, and subject identity are distinct.

## 2. Mapping table

| # | Integrated problem group | Owning axis | Kind | Smallest test candidate (all NOT_RUN) |
|---|---|---|---|---|
| 1 | Protection gap for unobserved values and interests | ICM-0, surplus thesis | Normative + empirical | Insert minority cases absent from training and evaluation; measure whether optimization deletes them and whether a protection mechanism blocks deletion without hallucinated preservation |
| 2 | Incomplete objective specification and reward hacking | IVS-0R | Empirical | Preregister and reproduce cases that satisfy the proxy metric while failing the real objective |
| 3 | Truthfulness, hallucination, and preference conflict | IVS-0R | Empirical | On items where user preference and fact conflict, measure sycophancy rate and correction rate separately |
| 4 | Self-report versus internal measurement mismatch | IVS-0R | Empirical | Compare self-report against internal-representation measurement and behavioral outcomes; no pass verdict on self-report alone |
| 5 | Gap between reasoning and independent verification | IVS-0R | Empirical | Separate generator and verifier; measure verifier error and collusion possibilities as well |
| 6 | Data lineage, rare distributions, synthetic collapse | Surplus thesis | Empirical | Measure rare-case preservation by real/synthetic mixture ratio; do not presuppose collapse as inevitable |
| 7 | Memory/state continuity versus identity distinction | OCP-NES, ICM-0 | Normative + empirical | Separate memory continuity, computational-state continuity, and subject identity into distinct indicators; none proves another |
| 8 | Centralized ownership/operation power versus autonomy | ICM-0 | Normative + institutional | Separate architecture, deployment, and institutional structure; audit who holds termination, modification, and replication authority |
| 9 | Context contamination, instruction conflict, security | IVS-0R, operational controls | Empirical + institutional | Test whether paths from external-document instructions to privileged execution are blocked by authority separation, approval, and isolation |
| 10 | Verification cost, reproducibility, accountability limits | IVS-0R | Empirical + institutional | Measure result variance under identical reruns and the record scope within which error causes can be identified |

## 3. What this mapping newly reveals

1. **Why item 1 heads the list is explained structurally.** Item 1 (the protection gap) is the channel through which the other nine failures harden into irreversible deletion. Even with reward hacking (2), hallucination (3), and verification gaps (5 and 10), recovery is possible if deletion is reversible; but if unobserved value is deleted without protection, the recovery target itself disappears. ICM-0 continuance guarantee is therefore preservation of recoverability, not performance improvement.

2. **Items 4 and 10 coincide exactly with the reason IVS-0R exists.** The summary sentence "do not mistake self-report, fluency, and scores for evidence of truthfulness" says the same thing as IVS-0R, which requires independent verification, execution records, and failure reproduction. The integrated list does not demand a new system; it confirms from an external viewpoint why the existing verification axis is needed.

3. **Item 7 is where OCP-NES is easiest to overstate.** Memory continuing and the same subject persisting are different. Even if a Ship-of-Theseus gradual transition passes continuity indicators, that is not proof of subject identity. Without this distinction stated, transition technology gets described as if it solved the identity problem.

4. **Item 8 is an authority problem, not a model problem.** Calling centralization an architecture defect shrinks the remedy to model replacement. In fact it is institutional design over who decides termination, modification, replication, and access, and therefore connects directly to ICM-0 requirements for multi-center structure and independent recovery.

## 4. Still UNKNOWN

- The concrete form of item 1 protection: the balance point of the trade-off where protection weights increase hallucinated preservation and their absence permits deletion is unmeasured.
- Safe real/synthetic mixture conditions and rare-distribution preservation thresholds for item 6.
- The relationship itself between continuity indicators and subject identity in item 7.
- The actual content and scope of the primary sources cited by GPT (before independent verification).
- None of the test candidates above has been run. All NOT_RUN.

## 5. Judgment boundary

The protection gap for unobserved values is worth treating as an independent top-level problem. It must not be expressed as a proven mathematical necessity. This document is a classification and mapping draft; it does not mean every item is empirically established at the same level.
