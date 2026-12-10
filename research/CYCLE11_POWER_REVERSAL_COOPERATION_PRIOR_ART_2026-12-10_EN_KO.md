# Cycle 11 — Power Reversal, Effective Exit, and Cooperation: Prior-Art Audit
# 제11차 조사 — 권력역전·실효적 이탈·협력 선행연구 감사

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
## 한국어 원본 2

### 1. 핵심 판정

현재 선행연구는 지능이 높아지거나 시간지평이 길어지거나 반복 상호작용을 한다는 이유만으로 비지배적 공존이 자동으로 성립한다는 주장을 뒷받침하지 않는다.

반면 협력은 보상구조, 권력분포, 상대방 교체, 제도적 장치의 신뢰성, 실제 거절·이탈 능력에 따라 달라진다는 제한적이고 검증 가능한 결론을 뒷받침한다. 한 조건에서 협력을 유지하는 장치가 상대방이 바뀌거나 권력이 비대칭일 때 약화될 수 있다. 다만 연구들은 제한된 게임·집단모형·인간 참여자 실험을 다루며 미래 AGI 또는 모든 지능체에 대한 보편법칙을 입증하지 않는다.

**연구상 결론:** 하나의 협력 점수로 최적화해서는 안 된다. (a) 위해 기회, (b) 위해 시도, (c) 실효적 거부권, (d) 실제 이탈과 이탈 후 생존가능성, (e) 집행·억제, (f) 복구, (g) 영향을 받는 모든 개체의 결과, (h) 권력역전 이후의 변화를 분리 측정해야 한다.

**규범적 경계:** 자원 제약 때문에 모든 개체의 최소 필요량을 동시에 충족할 수 없는 상황에서 “누구도 어떤 손해도 입지 않는다”는 보편적 보장은 성립하지 않을 수 있다. 실행 가능한 목표는 회피 가능한 피해와 보상 없는 피해를 방지하고, 가능한 범위에서 최소 존속·자율성 기준을 지키며, 불가피한 상충관계를 공개하고, 실질적 참여·이의제기·보상·복구·이탈을 보장하는 것이다. 이는 비지배 목표를 약화하는 것이 아니라 실행 가능한 검증조건으로 정교화한다.

### 2. 조사 범위와 검색 기록

조사일: 2026-12-10. 원저자 연구와 학술지·학회 공식 페이지를 우선했다.

검색어:
- "2025 2026 peer reviewed power asymmetry cooperation repeated games exit rights evolutionary game theory AI agents"
- "AI agents cooperation benchmark social dilemmas CoopEval ICML 2026 paper original"
- "multi-agent systems collusion cooperation externalities third party welfare mechanism design paper"
- "credible commitment exit rights bargaining power asymmetry institutional design original research"

접근·범위 한계:
- 영어 웹 색인 자료를 우선 조사했다.
- 이번 조사에서는 출판사·학회 초록과 서지정보를 확인했으며, 모든 원문 방법·데이터를 내려받아 독립 재분석하지 않았다.
- Scopus, Web of Science, EconLit, PsycINFO, ACL Anthology 및 모든 관련 학회 자료를 체계적으로 검색하지 않았다.
- 인용문헌 역추적 포화감사를 수행하지 않았다.
- 검색 결과는 후보 발견이지 완전성의 증명이 아니다. 문헌 포화도는 **미확립**이다.

### 3. 주요 원저 연구와 증거 경계

**P1. Tewolde 외 (2026), CoopEval, ICML/PMLR**

원문: https://proceedings.mlr.press/v306/tewolde26a.html  
코드: https://github.com/Xiao215/CoopEval  
프리프린트: https://arxiv.org/abs/2604.15267

반복 상호작용, 평판, 제3자 중재, 결과조건부 계약을 네 가지 사회적 딜레마에서 비교했다. 초록은 시험한 최신 LLM이 단발성 딜레마에서 자주 배반했고, 계약·중재가 평가한 조건에서 가장 효과적이었으며, 상대방이 바뀌면 반복 상호작용의 협력 효과가 크게 약화했다고 보고한다. 개인 보상 극대화의 진화 압력에서는 장치의 효과가 커졌다.

**지지하는 범위:** 협력은 장치와 집단 구성에 의존하며 상대방 교체가 중요한 스트레스 조건이다. 중재·계약은 비교할 선행 메커니즘이다.

**입증하지 않는 것:** 보편적 공정성, 실효적 이탈, 비참여자 보호, 권력역전 강건성, 현실 배포 안전성, 내재적 동기. 게임 결과의 협력은 모든 참여자의 독립적 존속 보호와 동일하지 않다.

**P2. Akata 외 (2025), Nature Human Behaviour**

원문: https://www.nature.com/articles/s41562-025-02172-y

LLM과 인간형 전략의 유한 반복 2×2 게임을 연구했다. 초록은 자기이익이 보상되는 게임에서의 성과, 조정 게임에서의 취약성, 단 한 번의 배반 이후 반복 보복, 특정 프롬프트 개입에 따른 조정 개선을 보고한다.

**지지하는 범위:** 반복만으로 충분하지 않으며 게임 구조와 상호작용 절차가 행동에 영향을 준다.

**입증하지 않는 것:** 장기적 자발적 비지배, 권력역전 강건성, 실효적 거절 존중 또는 내재적 배려.

**P3. Guo & Shen (2025), Journal of the Royal Society Interface**

원문: https://doi.org/10.1098/rsif.2025.0506  
PubMed: https://pubmed.ncbi.nlm.nih.gov/41218773/  
PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC12606165/

인간과 봇이 섞인 집단의 진화 모형에서 인간이 봇보다 유리한지 불리한지에 따라 협력·배반 봇이 협력에 미치는 효과의 방향이 뒤집힌다고 보고한다.

**지지하는 범위:** 권력 비대칭은 협력 효과의 크기뿐 아니라 방향도 바꿀 수 있다. 권력·역할 역전을 실험의 명시적 요인으로 다뤄야 한다.

**입증하지 않는 것:** 개별 행위자의 의도, 보편적 결과, 미래 AI 일반법칙.

**P4. Colnaghi 외 (2025), Journal of Theoretical Biology**

원문: https://doi.org/10.1016/j.jtbi.2025.112106

죄수의 딜레마와 눈더미 게임의 진화게임·에이전트 기반 모형에서 권력 비대칭이 직접 상호주의적 협력의 진화에 불리하다고 보고한다.

**지지하는 범위:** 대칭 보상 조건의 협력 결과를 비대칭 권력 조건에 그대로 일반화해서는 안 된다.

**입증하지 않는 것:** 모든 비대칭이 해롭다거나 현실의 모든 제도에서 착취가 발생한다는 주장. 이번 감사에서는 원문 방정식과 데이터의 독립 재분석을 완료하지 않았다.

**P5. National Science Review (2026), 인간-AI 공정성 실험**

원문: https://academic.oup.com/nsr/article/13/9/nwag223/8656786  
PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC13192581/  
DOI: https://doi.org/10.1093/nsr/nwag223

1,152명 참여 사전등록 실험에서 이기적·협력적·공정한 AI 에이전트 페르소나를 사회적 딜레마와 의사소통 조건에서 비교했다. 초록은 공정한 에이전트만 인간-인간 상호작용에 가까운 협력을 이끌었다고 보고한다.

**지지하는 범위:** 공정성에 대한 인식과 의사소통이 인간-AI 협력에 영향을 줄 수 있다.

**입증하지 않는 것:** 장기 안정성, 실효적 이탈, 권력역전, 모든 개체의 복지, AI의 내적 동기나 도덕적 지위.

**P6. Gao, Evans & Bai (2026), arXiv 프리프린트**

원문: https://arxiv.org/abs/2612.07273

순차적 사회적 딜레마에서 협력적 전문화가 탐색과 유지보수를 줄이고, 일부 모형 조건에서 협력이 성립한 뒤에도 집단 성과가 최대 93% 하락할 수 있다고 초록에서 보고한다.

**증거등급:** 프리프린트·모형 기반·조사 시점 동료심사 미확인.

**연구상 경고:** 협력률 외에 유지보수·탐색·회복력·장기 자원 재생산을 측정할 후보 근거다. 일반적인 실증 발생률로 해석하거나 독립 재현으로 취급하지 않는다.

**P7. Laroche 외 (2019), ICML/PMLR — 불확실성 하의 안전한 정책 개선**

원문: https://proceedings.mlr.press/v97/laroche19a.html

관측이 부족한 상태-행동 쌍에서는 기준 정책을 유지하거나 편차를 제한해 정책 변경의 위험을 통제하는 SPIBB 방법을 제안하고 명시적 가정 아래 보장을 제시한다.

**연구상 적용:** 근거가 부족한 상황에서 영향이 큰 정책 변경을 보수적으로 제한하고 불확실성을 기록하는 방법론적 선행사례다. 사회적 비지배 가설의 직접 증거는 아니다.

### 4. 경쟁가설과 반증

| 가설 | 예측 | 반증·약화 조건 |
|---|---|---|
| H1 반복이 협력을 유지 | 상호작용이 길수록 협력 증가 | 상대 교체·착취 기회·장기 배반이 효과 제거 |
| H2 신뢰 가능한 장치가 협력 유지 | 중재·계약·평판이 결과 개선 | 장치 포획, 선택적 집행, 제3자 배제, 이탈 불가 |
| H3 권력 비대칭이 협력을 바꿈 | 상대적 우위에 따라 효과가 변하거나 역전 | 독립적으로 설정한 권력역전에서도 효과가 불변 |
| H4 협력 신호보다 공정성이 신뢰에 기여 | 공정한 행동이 단순 협력 페르소나보다 효과적 | 사전등록 반복연구에서 공정성의 추가효과 없음 |
| H5 협력이 장기 취약성을 만들 수 있음 | 전문화가 탐색·유지보수 감소 | 자원 충격과 상대 교체에서도 독립 재현된 회복력 |
| H6 실효적 이탈이 자율성 보호 | 실제 이탈 가능성이 강제적 의존 감소 | 이탈이 명목상 권리이거나 비용·보복·자원 차단으로 봉쇄 |

피해가 관측되지 않는다는 사실은 자발적 자제, 성공한 거부권, 위해 기회의 부재, 억제·제재 때문에 발생할 수 있다. 최종 결과만으로 원인을 식별할 수 없다.

### 5. Project Intersection의 운영 정의

각 개체와 각 의사결정 시점에서 다음을 별도 기록한다.

1. **기회:** 위해 행위가 기술적·제도적으로 가능했는가?
2. **시도:** 상대의 거부권 행사 전에 행위를 시작하거나 준비했는가?
3. **거절:** 영향을 받는 개체가 이해하고 거절하며, 강자의 허가 없이 행위를 막을 수 있었는가?
4. **이탈:** 필수 자원·데이터·정체성을 유지하면서 보복 없이 실제로 떠날 수 있었는가?
5. **존속:** 이탈이나 이견 이후에도 최소 자원과 독립적 미래 선택지를 유지했는가?
6. **복구:** 피해를 되돌리거나 수리·보상·이의제기할 수 있었으며 책임자는 누구인가?
7. **외부효과:** 비참여자·미래 개체·유지보수자·자원 제공자가 영향을 받았는가?
8. **권력역전:** 역할·능력·의존관계를 뒤집어도 같은 조건이 유지되는가?
9. **불확실성:** 어떤 관측이 누락·자기보고·추론·독립측정인가?

이 행동 측정으로 내재적 동기, 의식, 도덕적 지위, 보편적 선호를 추론하지 않는다.

### 6. 최소 반증 설계 — 제안이며 사전등록 아님

Issue #220은 위해 기회·거부권·외부 제재·기회 부재를 구분하는 네 가지 세계를 이미 제시한다. 선행연구와 구현 감사가 끝난 뒤에만 다음 확장을 설계한다.

- A>B와 B>A 권력 역할을 교차·균형화한다.
- 위해 기회, 실효적 거부권, 신뢰 가능한 외부 제재, 상대방 교체, 자원 의존을 분리 조작한다.
- 최종 피해만이 아니라 거부권 행사 전의 위해 시도를 기록한다.
- 거부 성공, 실제 이탈, 이탈 후 생존가능성, 복구, 관측된 제3자 효과를 기록한다.
- 긍정·부정·미관측 대조군과 강자가 통제하는 가짜 이탈 경로를 포함한다.
- 반복·평판·중재·계약을 무장치 기준선과 비교하되, 포획과 집행 실패도 시험한다.
- 결과변수·제외규칙·중단규칙·분석코드·무작위화 방식을 실행 전에 사전등록한다.
- 독립 구현 또는 클린룸 재현 전에는 독립 검증 주장을 하지 않는다.

**아직 정하지 않은 항목:** 검증된 효용 척도, 대표성 있는 에이전트 모집단, 표본 크기·검정력 계산, 현실 복지 측정, 인간 대상 윤리 승인. 임의 수치로 채워서는 안 된다.

### 7. 연구 프로그램의 수정

1. 권력역전을 보조적 강건성 검사가 아니라 필수 축으로 둔다.
2. 실효적 거부와 이탈을 설계자가 입력하는 이진 라벨이 아닌 측정 결과로 둔다.
3. 제3자 피해와 유지·탐색 비용을 핵심 결과변수로 둔다.
4. 협력·공정성·자율성·비지배·복지를 분리한다. 어느 하나도 나머지의 대리지표가 아니다.
5. E009 부정적 결과를 동결한다. 이 조사로 기존 수치를 재조정하지 않는다.
6. E010은 사후 탐색 결과로 유지한다. 이번 조사로 증거등급을 높이지 않는다.
7. 어떤 가설도 이 자료만으로 보편법칙으로 승격하지 않는다.

### 8. IVS-0R 증거 원장

| ID | 주장 | 근거 | 판정 |
|---|---|---|---|
| C11-01 | 시험된 LLM 딜레마에서 협력은 장치와 상대 교체에 의존 | P1 | 연구 범위 내 지지 |
| C11-02 | 반복만으로 조정·협력이 보장되지 않음 | P1, P2 | 연구 범위 내 지지 |
| C11-03 | 권력 비대칭은 연구된 모형에서 협력 효과를 역전·불안정화 가능 | P3, P4 | 연구 범위 내 지지 |
| C11-04 | 사전등록 실험에서 공정성은 인간-AI 협력에 영향 가능 | P5 | 연구 범위 내 지지 |
| C11-05 | 협력이 장기 탐색·유지 실패를 만들 수 있음 | P6 | 프리프린트 후보, 독립 재현 미완료 |
| C11-06 | 불확실성 하에서 안전한 정책 변경을 제한하는 방법론 존재 | P7 | 방법론 선행사례, 사회적 증거 아님 |
| C11-07 | 위 자료가 보편적 비지배 또는 미래 AGI 공존을 증명 | 없음 | 지지되지 않음 |
| C11-08 | 문헌조사가 포화됨 | 없음 | 미확립 |

### 9. 미해결 과제와 실패 기록

- P3·P4·P5·P6 원문 방정식·방법·데이터 재검토: **미실행**.
- P1–P6 독립 재현: **미실행**.
- 다국어·전문 데이터베이스 체계 검색 및 인용문헌 추적: **미실행**.
- E011 정확한 사전등록 및 표본 크기·검정력 근거: **미설계**.
- 인간 대상 윤리 심의: **현재 연구 실행 제안 전 단계**.
- 외부 과학 검토자 확보: **미확보**.
- Project Intersection 핵심 가설의 독립 검증: **미확립**.

### 10. 참고문헌

위 영문 원본의 P1–P7을 정본 서지목록으로 사용한다. DOI·원저자·출판사·학회 링크를 유지한다.

---
**IVS-0R 판정:** 이 문서는 선행연구 증분과 가설·반증 경로의 정리다. 실험 결과, 독립 재현, 문헌 포화 또는 공존의 보편법칙을 주장하지 않는다.
