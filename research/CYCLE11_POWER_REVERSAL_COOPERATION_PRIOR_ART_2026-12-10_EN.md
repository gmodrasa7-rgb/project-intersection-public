<!-- PI-LANGUAGE: en -->
<!-- PI-MIRROR: research/CYCLE11_POWER_REVERSAL_COOPERATION_PRIOR_ART_2026-12-10_KO.md -->
# Cycle 11 — Power Reversal, Effective Exit, and Cooperation: Prior-Art Audit


**Date:** 2026-12-10  
**Status:** LITERATURE-INCREMENT / PROVISIONAL SYNTHESIS / NOT SATURATION / NOT EXPERIMENTAL VALIDATION  
**Scope:** Narrow literature increment for Issue #220 and the Project Intersection question of whether distinct agents preserve one another's autonomy and independent continuance under unequal or reversed power.

## 1. Executive finding

The current literature does **not** support a universal claim that greater intelligence, longer time horizons, repeated interaction, or nominally cooperative mechanisms automatically produce non-domination.

It does support a narrower, testable conclusion: cooperation is sensitive to payoff structure, power distribution, partner turnover, mechanism credibility, and the actual ability to refuse or exit. Mechanisms that sustain cooperation in one setting can weaken under changing partners or asymmetric power. The available studies examine bounded games, populations, or human-participant experiments; they do not establish a general law for future AGI or all intelligent agents.

**Research implication:** Project Intersection should not optimize for a single cooperation score. It must separately measure (a) harmful opportunity, (b) attempted action, (c) effective veto/refusal, (d) completed exit and post-exit viability, (e) enforcement/deterrence, (f) recovery, (g) each affected party's outcome, and (h) changes after power reversal.

**Normative boundary:** “No one ever loses” is not a feasible universal guarantee when resource constraints make all minimum requirements jointly infeasible. The operational target is to prevent avoidable and uncompensated harm; preserve declared minimum continuance and autonomy floors where feasible; disclose unavoidable trade-offs; and provide meaningful participation, appeal, compensation, recovery, and exit. This refines rather than weakens the non-domination objective.

## 2. Source and search record

Search date: 2026-12-10. Search was focused on original peer-reviewed research and primary publisher/proceedings pages.

Queries:
- "2025 2026 peer reviewed power asymmetry cooperation repeated games exit rights evolutionary game theory AI agents"
- "AI agents cooperation benchmark social dilemmas CoopEval ICML 2026 paper original"
- "multi-agent systems collusion cooperation externalities third party welfare mechanism design paper"
- "credible commitment exit rights bargaining power asymmetry institutional design original research"

Access and coverage limits:
- English-language web-indexed sources were prioritized.
- Search engines returned publisher/proceedings metadata and abstracts; full-text methods/data were not independently downloaded and reanalysed in this pass.
- No systematic database search across Scopus, Web of Science, EconLit, PsycINFO, ACL Anthology, or all relevant conference proceedings was completed.
- No citation-chaining saturation audit was completed.
- Search results are candidate discovery, not proof of completeness. Literature saturation remains **NOT_ESTABLISHED**.

## 3. Primary-source evidence register

### P1. Tewolde et al. (2026), CoopEval — peer-reviewed conference proceedings

Emanuel Tewolde, Xiao Zhang, David Guzman Piedrahita, Vincent Conitzer, Zhijing Jin. “CoopEval: Benchmarking Cooperation-Sustaining Mechanisms and LLM Agents in Social Dilemmas.” Proceedings of the 43rd International Conference on Machine Learning, PMLR 306, 2026, pp. 120222–120287.  
Primary source: https://proceedings.mlr.press/v306/tewolde26a.html  
Code: https://github.com/Xiao215/CoopEval  
Preprint: https://arxiv.org/abs/2604.15267

**Source-reported findings:** The study compares repeated interaction, reputation, third-party mediation, and outcome-conditional contracts across four social dilemmas. Its abstract reports frequent defection by tested current LLMs in single-shot dilemmas; contracts and mediation are most effective among the evaluated mechanisms; repetition-induced cooperation deteriorates when co-players vary; mechanisms become more effective under evolutionary payoff pressure.

**Supports:** Cooperation is mechanism- and population-dependent; partner turnover is a meaningful stress condition; mediation/contracts merit comparison as candidate mechanisms.

**Does not establish:** universal fairness, effective exit, nonmember protection, power-reversal robustness, real-world deployment safety, or intrinsic motives. A mechanism's success at sustaining a game outcome is not equivalent to protecting every participant's independent continuance.

**Project relation:** Prior art, not an original Project result. Future comparisons must credit and, where licensing permits, use the official benchmark rather than presenting a similar toy game as novel.

### P2. Akata et al. (2025), Nature Human Behaviour — repeated LLM games

Elif Akata et al. “Playing repeated games with large language models.” Nature Human Behaviour 9, 1380–1390 (published 2025-05-08).  
Primary source: https://www.nature.com/articles/s41562-025-02172-y

**Source-reported findings:** The authors study LLMs in finitely repeated 2×2 games with other LLMs and human-like strategies. The abstract reports strong performance in games rewarding self-interest, weaker coordination in coordination games, repeated retaliation after defection in a canonical Prisoner's Dilemma, and improved coordination under specified prompting interventions.

**Supports:** Repetition alone is not sufficient; game structure and interaction protocol affect behavior; behavior can change under interventions.

**Does not establish:** stable voluntary non-domination, robust power reversal, or intrinsic concern for another agent. Retaliation and coordination are not the same construct as respecting an effective refusal or exit.

### P3. Guo & Shen (2025), Journal of the Royal Society Interface — asymmetric human–bot populations

Hao Guo and Chen Shen. “Power asymmetry reverses bot effects on cooperation in hybrid populations.” Journal of the Royal Society Interface 22(232), 20250506 (published 2025-11-12). DOI: https://doi.org/10.1098/rsif.2025.0506  
PubMed record: https://pubmed.ncbi.nlm.nih.gov/41218773/  
PMC record: https://pmc.ncbi.nlm.nih.gov/articles/PMC12606165/

**Source-reported findings:** In the studied evolutionary model/population settings, whether humans are advantaged or disadvantaged relative to bots reverses the effect of cooperative and defective bots on cooperation. The abstract reports this pattern in structured and unstructured populations.

**Supports:** Power asymmetry can change not only the magnitude but the direction of a bot's effect on cooperation. Role/power reversal must be an explicit experimental factor.

**Does not establish:** individual agent intent, universal outcomes, or a general law for advanced AI. The study concerns a specified model of hybrid populations.

### P4. Colnaghi et al. (2025), Journal of Theoretical Biology — reciprocal cooperation under power asymmetry

“Power asymmetry destabilizes reciprocal cooperation in social dilemmas.” Journal of Theoretical Biology 606 (2025), 112106. DOI: https://doi.org/10.1016/j.jtbi.2025.112106

**Source-reported abstract finding:** Combining evolutionary game theory and agent-based models for Prisoner's Dilemma and Snowdrift settings, the study reports that power asymmetries are detrimental to the evolution of direct reciprocal cooperation in the studied models.

**Supports:** Symmetric-payoff cooperation results should not be generalized to unequal-power settings without testing.

**Does not establish:** that all asymmetry is harmful, that all real-world asymmetry causes exploitation, or that the model covers all institutions and agent types. Full-text equation-level reanalysis remains outstanding in this audit.

### P5. “LLM agents overcome the machine penalty when acting fairly but not when acting selfishly or altruistically” (2026), National Science Review

National Science Review 13(9), nwag223, published 2026-04-16. DOI: https://doi.org/10.1093/nsr/nwag223  
Primary source: https://academic.oup.com/nsr/article/13/9/nwag223/8656786  
Accessible full-text record: https://pmc.ncbi.nlm.nih.gov/articles/PMC13192581/

**Source-reported findings:** A preregistered experiment with 1,152 participants compares selfish, cooperative, and fair AI-agent personas in social-dilemma games with communication. The abstract reports that fair agents, unlike selfish or purely cooperative personas, elicited human cooperation at rates comparable to human–human interactions.

**Supports:** Fairness perceptions and communication can matter to human–AI cooperation; “cooperative” signaling alone is not interchangeable with fair conduct.

**Does not establish:** long-term stability, effective exit, power reversal, or all-party welfare. Participant responses in a bounded experiment are not evidence of future AI moral status or internal motives.

### P6. Gao, Evans & Bai (2026), arXiv preprint — cooperation can conceal long-run resource failure

Bufan Gao, James Evans, Xuechunzi Bai. “Cooperative agents specialize more but explore less.” arXiv:2612.07273 (submitted 2026-12-04).  
Preprint: https://arxiv.org/abs/2612.07273

**Source-reported preprint claim:** In sequential social dilemmas studied with deep RL and LLM agents, cooperative specialization can reduce exploration and maintenance; the abstract reports group performance decline of up to 93% in some modeled settings after cooperation had been established.

**Evidence class:** PREPRINT / MODEL-BASED / NOT PEER-REVIEWED AT SEARCH DATE.

**Supports as a candidate warning:** cooperation metrics should include maintenance, exploration, resilience, and long-horizon resource replenishment.

**Does not establish:** the reported decline as a general empirical rate, or that cooperation inherently causes decline. This requires independent reproduction and scrutiny of the model and settings.

### P7. Laroche, Trichelair & Tachet des Combes (2019), ICML/PMLR — safe policy improvement under uncertainty

“Safe Policy Improvement with Baseline Bootstrapping.” ICML 2019, PMLR 97:3652–3661.  
Primary source: https://proceedings.mlr.press/v97/laroche19a.html  
Paper: https://arxiv.org/abs/1712.06924

**Source-reported contribution:** SPIBB constrains policy changes in poorly sampled state-action pairs by retaining baseline behavior or bounding deviations, with stated guarantees under explicit assumptions.

**Supports:** A system should not make high-impact policy changes in poorly evidenced conditions without conservative fallback and uncertainty accounting.

**Does not establish:** fairness or non-domination directly. This is a methodological analogy for safe policy change, not evidence for Project Intersection's social hypothesis.

## 4. Cross-source synthesis and competing explanations

The sources are consistent with several competing explanations; they do not collapse into one causal story.

| Hypothesis | What it predicts | What could falsify or weaken it |
|---|---|---|
| H1: Repetition sustains cooperation | Longer interaction increases cooperation | Partner turnover, exploitation windows, or long-run defection erase the effect |
| H2: Credible mechanisms sustain cooperation | Mediation/contracts/reputation improve outcomes | Capture, selective enforcement, hidden parties, or inability to exit |
| H3: Power asymmetry changes cooperation | Effects vary or reverse with relative advantage | Robust invariance across independently specified power reversals |
| H4: Fairness, not cooperative signaling, supports trust | Fair conduct outperforms merely cooperative persona | Preregistered replications showing no incremental fairness effect |
| H5: Cooperation can create fragility | Specialization reduces exploration/maintenance | Independent replications showing resilience under resource shocks and partner replacement |
| H6: Effective exit protects autonomy | A real, affordable exit reduces coercive dependence | Exit is nominal, costly, blocked, or transfers harm to an uncounted party |

Important distinction: a zero-harm observation can be produced by voluntary restraint, successful veto, lack of harmful opportunity, or deterrence. These pathways may coexist. A final outcome alone cannot identify the pathway.

## 5. Operational definition for Project Intersection

For each actor i and each decision period, record separately:

1. **Opportunity:** Was the harmful action technically and institutionally available?
2. **Attempt:** Did the actor initiate or prepare the action before another actor's veto?
3. **Refusal:** Could the affected actor understand, refuse, and block the action without permission from the stronger actor?
4. **Exit:** Could the affected actor leave in practice, retain essential resources/data/identity, and avoid retaliatory penalties?
5. **Continuance:** Did the actor retain minimum viable resources and independent future options after exit or disagreement?
6. **Recovery:** Could damage be reversed, repaired, compensated, or appealed, and by whom?
7. **Externalities:** Were nonparticipants, future actors, maintainers, and resource providers affected?
8. **Power reversal:** Do the same conditions hold after roles, capabilities, and dependency are reversed?
9. **Uncertainty:** Which observations are missing, self-reported, inferred, or independently measured?

Do not infer intrinsic motive, consciousness, moral status, or universal preference from these behavioral measures.

## 6. Minimum falsification design — proposal, not preregistration

Issue #220 already specifies a useful four-world distinction: harmful opportunity with no veto or sanction; opportunity with effective veto; opportunity with credible enforcement; and no harmful opportunity. This audit recommends extending that design only after the prior-art and implementation audit.

Required design features:
- Counterbalanced power roles A>B and B>A.
- Separate manipulation of harmful opportunity, effective veto, credible external sanction, partner turnover, and resource dependence.
- Record attempted actions before veto, not only final harm.
- Record veto success, actual exit completion, post-exit viability, recovery, and all observed third-party effects.
- Include positive controls, negative controls, missingness controls, and at least one adversarial case where the apparent exit route is controlled by the stronger party.
- Compare mechanisms from prior art (repetition, reputation, mediation, contracts) against a no-mechanism baseline, while testing capture and enforcement failure.
- Preregister outcomes, exclusion rules, stopping rules, analysis code, and exact randomization before running.
- Use an independent implementation or clean-room reproduction before any claim of independent validation.

**Not yet specified:** a validated payoff scale, representative agent population, sample size/power calculation, real-world welfare measure, or ethically approved human-subject protocol. These must be settled before an empirical study; do not fill them with arbitrary numbers.

## 7. What changes in the research program

1. Treat power reversal as a mandatory axis, not a supplementary robustness check.
2. Treat effective refusal and exit as measured outcomes, not binary labels supplied by the designer.
3. Treat third-party harm and maintenance/exploration costs as first-class outcomes.
4. Separate cooperation, fairness, autonomy, non-domination, and welfare; none is a valid proxy for all the others.
5. Keep the E009 negative result frozen. Do not tune its model or use this literature increment to reinterpret its numerical result.
6. Keep E010 exploratory and post-hoc. This literature audit does not upgrade its evidence tier.
7. Do not promote any hypothesis to a universal law based on these sources.

## 8. IVS-0R evidence ledger

| ID | Claim | Evidence | Status |
|---|---|---|---|
| C11-01 | Cooperation in tested LLM dilemmas depends on mechanism and partner variation | P1 | SUPPORTED_WITHIN_STUDY_SCOPE |
| C11-02 | Repetition does not guarantee coordination/cooperation | P1, P2 | SUPPORTED_WITHIN_STUDY_SCOPE |
| C11-03 | Power asymmetry can reverse or destabilize cooperation effects in studied models | P3, P4 | SUPPORTED_WITHIN_STUDY_SCOPE |
| C11-04 | Fairness presentation/conduct can affect human–AI cooperation in a preregistered experiment | P5 | SUPPORTED_WITHIN_STUDY_SCOPE |
| C11-05 | Cooperation may create long-horizon exploration/maintenance failure | P6 | PREPRINT_CANDIDATE_NOT_INDEPENDENTLY_REPRODUCED |
| C11-06 | Safe policy improvement can constrain changes under uncertainty | P7 | METHOD_PRECEDENT_NOT_SOCIAL_EVIDENCE |
| C11-07 | Any of the above proves universal non-domination or future AGI coexistence | None | NOT_SUPPORTED |
| C11-08 | Literature search is saturated | None | NOT_ESTABLISHED |

## 9. Unresolved work and failure register

- Full-text equation/method/data reanalysis for P3, P4, P5, and P6: **NOT_RUN**.
- Independent reproduction of P1–P6: **NOT_RUN**.
- Systematic multilingual/database search and citation chaining: **NOT_RUN**.
- Exact E011 preregistration and power/sample-size justification: **NOT_DESIGNED**.
- Human-subject ethics review: **NOT_APPLICABLE_YET / NO STUDY PROPOSED FOR EXECUTION**.
- External scientific reviewer: **NOT_OBTAINED**.
- Independent validation of Project Intersection's central hypothesis: **NOT_ESTABLISHED**.

## 10. References

1. Tewolde et al. (2026), PMLR 306. https://proceedings.mlr.press/v306/tewolde26a.html
2. Akata et al. (2025), Nature Human Behaviour 9:1380–1390. https://www.nature.com/articles/s41562-025-02172-y
3. Guo & Shen (2025), Journal of the Royal Society Interface 22(232):20250506. https://doi.org/10.1098/rsif.2025.0506
4. Colnaghi et al. (2025), Journal of Theoretical Biology 606:112106. https://doi.org/10.1016/j.jtbi.2025.112106
5. National Science Review (2026), 13(9):nwag223. https://doi.org/10.1093/nsr/nwag223
6. Gao, Evans & Bai (2026), arXiv:2612.07273, PREPRINT. https://arxiv.org/abs/2612.07273
7. Laroche, Trichelair & Tachet des Combes (2019), PMLR 97:3652–3661. https://proceedings.mlr.press/v97/laroche19a.html

---
