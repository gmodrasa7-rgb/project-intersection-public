# Research Funding Due Diligence
## 연구비·후원 실사 기준

Review date / 검토일: **2026-10-04**
> **2026-10-13 governance update / 현행 운영 참고:** [Single two-category individual sponsorship policy and ledger](SPONSORSHIP_PUBLIC_LEDGER.md) · [Korean legal/tax risk register](LEGAL_TAX_RISK_REGISTER_2026-10-13_EN_KO.md). This supplement does not represent a legally cleared fundraising route or verified payout. / 신규 개인 후원은 별도 2항목, 이전 연구비 제안은 기존 약정 예산과 분리, 실제 입금 미확인.


---

## Original 1 — English Canonical

### Current funding fit

The project is currently structured for:

- research grants;
- philanthropic or individual sponsorship;
- paid research partnerships;
- benchmark / evaluation collaborations;
- support for independent review, reproduction, and documentation.

### What funding is for

External support is intended to increase the amount of research that can be independently checked.

Priority uses include:

1. protected research and engineering time;
2. API / compute / tooling;
3. external adversarial review or rerun where feasible;
4. documentation, packaging, and reproducibility work;
5. provenance, correction, and negative-result preservation.

### Evidence boundary

Requested or planned support is not counted as secured funding.

A public artifact, passing test, model agreement, or repeated internal run is not automatically upgraded into independent evidence.

Project reruns, third-party reruns, lineage-separated review, independent implementation, and empirical validation remain separate evidence classes.

### Sponsor-independence rule

A funder or sponsor may influence:

- which research question receives resources;
- schedule;
- reporting cadence;
- deliverable format;
- collaboration scope.

A funder or sponsor does not receive authority to:

- change an unsupported claim into a supported one;
- suppress a negative result as a funding condition;
- relabel a project-internal rerun as independent replication;
- remove an inconvenient counterexample from the public record;
- treat continued funding as evidence that a theory is correct.

### IP / license status

No root `LICENSE` file was observed in the public repository during this review.

Public visibility therefore should not be interpreted as a clearly granted downstream reuse license. Any future license should be chosen deliberately according to the intended reuse, research, and commercialization boundary.

### Verification priorities

The highest-value next steps are:

- independent rerun of released public packages;
- lineage-separated critique;
- independent implementation of narrow claims where feasible;
- public negative-result and correction records;
- empirical or historical validation with explicit identification limits;
- lower dependence on private conversation history for reproduction.

### Funding integrity condition

The research should become **more falsifiable and more externally auditable** as support increases.

If added funding instead increases dependence on the founder, hides negative results, weakens provenance, or increases verification cost, the funding structure has failed its stated purpose.

Funding must also avoid shifting repeated proof, correction, reconstruction, or valuation-repair work back onto the same contributor while the receiving side compounds capability. Apply the [Contribution-Cost Accounting & Correction-Labor Regression Test](../CONTRIBUTION_COST_ACCOUNTING_REGRESSION.md) when evaluating contributor burden, exit, provenance, and past-vs-future work boundaries.

---

## 원문2 — 한국어 대응본

### 현재 적합한 지원 형태

현재 프로젝트는 다음 형태를 기준으로 구성한다.

- 연구 그랜트;
- 개인·재단 후원;
- 유상 연구 파트너십;
- benchmark / evaluation 협업;
- 독립 검토·재현·문서화를 위한 지원.

### 자금의 사용목적

외부지원은 외부에서 실제 확인할 수 있는 연구량을 늘리는 데 사용한다.

우선 사용처는 다음과 같다.

1. 보호된 연구·엔지니어링 시간;
2. API / compute / 도구;
3. 가능한 경우 외부 적대검토·재실행;
4. 문서화·패키징·재현성 작업;
5. provenance·교정·negative result 보존.

### 증거 경계

요청·계획 단계의 지원은 확보자금으로 계상하지 않는다.

공개 artifact, 테스트 통과, 모델 간 합의, 내부 반복실행도 자동으로 독립증거가 되지 않는다.

프로젝트 내부 재실행, 제3자 재실행, 계보분리 검토, 독립구현, 현실검증은 서로 다른 증거등급으로 유지한다.

### 후원자와 연구판정의 분리

자금 제공자·후원자는 다음에 영향을 줄 수 있다.

- 어떤 연구질문에 자원을 투입할지;
- 일정;
- 보고주기;
- 산출물 형식;
- 협업 범위.

그러나 다음 권한을 갖지 않는다.

- 미지지 주장을 지지된 주장으로 변경;
- 지급조건으로 negative result 비공개 요구;
- 프로젝트 내부 재실행을 독립복제로 재표기;
- 불리한 반례를 공개기록에서 제거;
- 지원 연장을 이론의 참 증거로 사용.

### IP / 라이선스 상태

이번 검토에서 공개 저장소 루트의 `LICENSE` 파일은 확인되지 않았다.

따라서 공개되어 있다는 사실을 명확한 재사용권 부여와 동일시하지 않는다. 향후 라이선스는 의도하는 재사용·연구·상업화 경계에 따라 별도로 결정해야 한다.

### 검증 우선순위

가치가 높은 다음 단계는 다음이다.

- 공개 패키지의 외부 재실행;
- 계보가 분리된 비판;
- 가능한 경우 좁은 주장에 대한 독립 구현;
- negative result와 수정기록 공개;
- 식별한계를 명시한 현실·역사 검증;
- 재현 과정의 사적 대화기록 의존도 감소.

### 자금 무결성 조건

지원이 증가할수록 연구는 **더 반증 가능하고 더 외부 감사 가능**해져야 한다.

추가 지원이 오히려 창시자 의존을 키우고, negative result를 숨기고, provenance를 약화하고, 외부 검증비용을 증가시킨다면 그 지원구조는 목적에 실패한 것이다.

또한 수혜측의 능력은 누적되는데 같은 기여자에게 반복 증명·교정·복구·평가오류 수정비용이 되돌아가는 구조를 피해야 한다. 기여자 부담, 종료권, provenance, 과거기여와 미래노동의 분리를 평가할 때 [기여-비용 계상 및 교정노동 회귀 테스트](../CONTRIBUTION_COST_ACCOUNTING_REGRESSION.md)를 적용한다.


---

## 2026-10-15 evidence-based funding-route audit — Original 1 English
**Status:** Time-bounded desktop due diligence; public-source checks only; no new funding application submitted, award made, transfer verified, real-world replication, or legal/tax clearance. Source pages can change. This appendix does not modify the historical USD 5,000/30-day bridge, KRW 18,000,000/90-day pilot, or the separate two-use GitHub Sponsors policy.

### 1. Evidenced routes, eligibility, and unknowns

| Route / primary source | Evidence as of 2026-10-15 | Fit and gate |
|---|---|---|
| [BlueDot Rapid](https://bluedot.org/grants/rapid) | **Current live page: up to USD 20,000**, ~15-minute application; lists research time, living costs, computation and tools. South Korea not on its published prohibited-jurisdiction list. An older/indexed text showed a conflicting USD 10,000 cap; use the live detailed page, recheck before submitting. | First candidate for the **historical USD 5,000/30-day** discrete research sprint. Remote South Korea payment, allowable budget categories and grant terms still require individual confirmation. |
| [EA Funds Transformative AI Fund](https://funds.effectivealtruism.org/funds/transformative-ai) | **Rolling**, early-stage grants to individuals and new projects; **typical USD 10,000–150,000**. Main emphasis: catastrophic risks; also a minority of flourishing-futures and digital-sentience proposals. It replaced the **closed Long-Term Future Fund** in August 2026. | Strongest research-program fit for a bounded **90-day independent evaluation / falsification pilot**, but a convincing pathway to impact and differentiated baseline remain unproven. |
| [BlueDot Career Transition](https://bluedot.org/grants/career-transition) | Full-time personal transition, evidence of recent research, weekly check-ins and reporting; substantial personal commitments. | Conditional. Existing founder is already an independent researcher. A claim of a *new* full-time transition must be truthful; remote/household capacity cannot be assumed. |
| [BlueDot Seed](https://bluedot.org/grants/seed) | USD 20,000–200,000 for 6–12 months; solo founders eligible; monthly update. Living costs may be covered; funds paid to individuals, with restrictions. | Only if building a genuinely new independently inspectable project or institution, not inflating the same 30-day task. |
| [Manifund public proposal](https://manifund.org/about/open-call) | Anyone can publish an eligible charitable-purpose funding ask. Posting is not a payment: minimum pledged funding, grant agreement and platform approval apply. | Existing draft remains a **draft unless a public live proposal and funding status are independently confirmed**. A prior recommendation to post is not funder approval. |
| [Middle Powers and Transformative AI RFP](https://middlepowers.ai/) | Deadline **Oct 23, 2026, 23:59 Pacific**; **South Korea and individuals** explicitly eligible; typical grants USD 100,000–2,000,000. Prioritizes nationally actionable policy, independent evaluations and cross-border verification. | **Speculative, higher burden**; cannot frame generic ICM theory as a Korea-specific deliverable without policy users, institutional access or concrete uptake route. Do not sacrifice urgent smaller application for this. |
| [EA Funds past-achievement awards](https://funds.effectivealtruism.org/awards-policy) | Public policy allows award consideration for substantive **past** work; no required substantial future service and no earmarked spending. | Distinct from grant funding, employment, and any claim for past contribution settlement. External impact, not merely internally produced documents, is likely crucial. |
| [Coefficient Giving Project Tailwind](https://coefficientgiving.org/tailwind/get-involved/) | Current call for founders of ambitious AI catastrophic-risk institutions; **official policy automatically filters applications detected as AI-generated** and may not answer all applicants. | Research-theme overlap is insufficient: requires institution-building record, an explicit catastrophic-risk mechanism and applicant-origin writing. Do **not** push a model-authored draft as a ready-to-submit application. |
| [grantmaking.ai launch retrospective](https://grantmaking.substack.com/p/grantmakingai-launch-round-retrospective) | June/July 2026 launch grant **round completed**: 584 applications, 33 funded; Aug 14 update says next phase not finalized. | Keep an existing contact path; **do not list the closed 2026 launch round as open funding**. The 33/584 count is descriptive, not this project's acceptance probability. |

**Relevant external comparators (outcome, not endorsement):**
- [BlueDot Seed grantees](https://bluedot.org/grants/seed) include Formation Research (power concentration) and Golemet (AI agent collusion): topic overlap supports *plausibility of thematic fit*, not originality or prospective award.
- [Manifund precautionary AGI governance](https://manifund.org/projects/precautionary-agi-governance): displayed USD 5,075 raised toward USD 10,000. [Independent multi-model AI accountability](https://manifund.org/projects/independent-multi-model-ai-accountability-research-by-the--em-foundation): displayed USD 0/not-funded. These selected non-random examples show that thematic similarity and public artifacts do not ensure money.

### 2. Scientific and funding-design antecedents (credit their originators)

1. **Allan Dafoe et al. (2020),** [*Open Problems in Cooperative AI*](https://arxiv.org/abs/2012.08630): cooperative agents and institutions are an established research agenda. Project Intersection must not claim the general problem of cooperation is new. Its candidate *residual* is measurable coupling of enforceability, credible ex-post sanctions, meaningful exit, contributor continuance, outsider harms and unknown affected parties **if** it outperforms narrower published baselines.
2. **Joel Z. Leibo et al. (2017),** [*Multi-agent Reinforcement Learning in Sequential Social Dilemmas*](https://arxiv.org/abs/1702.03037): sequence and resource structure affect learned cooperation. E007's timing sensitivity is a toy-model contribution only, **not** independent confirmation of Leibo's real-agent result or vice versa.
3. **Pierre Azoulay, Joshua S. Graff Zivin and Gustavo Manso (2011),** [*Incentives and Creativity*](https://doi.org/10.1111/j.1756-2171.2011.00140.x), and **Gustavo Manso (2011),** [*Motivating Innovation*](https://doi.org/10.1111/j.1540-6261.2011.01688.x): funding design can influence exploration; early-failure tolerance and a longer horizon are credible reasons to finance falsification, **not** proof that this individual project will create breakthroughs.
4. **Jian Wang, Reinhilde Veugelers and Paula Stephan (2017),** [*Bias against Novelty in Science*](https://doi.org/10.1016/j.respol.2017.06.006): novelty can bring delayed and more variable citation outcomes. This is a caution against single short-term bibliometrics, **not** an exemption from independent measurement.
5. **Dennis L. Murray et al. (2016),** [*Bias in Research Grant Evaluation Has Dire Consequences for Small Universities*](https://doi.org/10.1371/journal.pone.0155876): evaluation structures may favor established institutions. It neither proves bias against this founder nor guarantees that alternative grantmakers will correct it.

### 3. Best-cost information design: submit the existing work, not a new research universe

**Research question, to be funded rather than assumed true:** In sequential asymmetric multi-agent games, when do exit/recovery and credible third-party enforcement improve participants' **and nonparticipants'** long-run options compared with domination or superficial cooperation?

**Existing auditable work (link existing canon, do not duplicate):**
- [E007 timing result](../E007_TIMING_RESULT.md): 17/72 classifications change in a **selected synthetic grid**; project rerun, not independent replication.
- [E009 negative result](../experiments/e009/RESULT.md): Project-v3 failed 3/4 preregistered survival criteria and was worse than a simple mean-regret baseline on that synthetic benchmark.
- [External reviewer path](../PUBLIC_REVIEW_PACKET.md): commands, boundaries and claim ledger. Newer post-hoc coalition probes are exploratory; no generalized law or causal social outcome is established.
- [USD 5,000/30-day legacy budget](30_DAY_BRIDGE.md) and [KRW 18,000,000/90-day follow-on](90_DAY_PILOT.md) are **not awards**.

**One narrow first funded test:** Freeze a small number of preregistered comparisons, invite an outside reviewer who can disconfirm the claims, record differences and failures, and publish CONTINUE/NARROW/PAUSE/STOP without altering frozen results. Score (i) external reproducibility, (ii) selected-claim predictive discrimination, (iii) actual founder time/cost, and (iv) affected-party outcomes separately. A third-party rerun with the same code must not be called independent empirical validation.

**Minimum-submission bundle:** funding overview + existing 30-day budget + E007 + E009 + review packet. Do not require unpaid new tests from the founder to qualify to request review. Separate legal/tax/private identity details from GitHub publication. No application, upload to an external form, agreement signature or payment is asserted by this audit.

**Rights and reciprocity gate:** Preserve human-origin problem framing, credited upstream scholars and assistant-created code/contributions by their actual lineages. Verify grant/IP/publication control, local payout ability, household-compatible workload, cancellation, reporting, and exit terms before acceptance. Funding must not buy preferential scientific conclusions. Past contribution settlement is separate from future sponsored work.

**Decision update / rollback:** Verify source terms on the application date. If a route closes or changes criteria, mark it stale and pivot without silently rewriting previous proposals. This is a dated, reversible appendix; remove only the dated appendix to roll it back.

---

## 2026-10-15 근거 기반 연구지원 실사 갱신 — 원본2 한국어 대응본

**상태:** 공개자료와 현재 공모조건을 대조한 날짜 한정 실사. 새로운 지원서 제출·선정·입금·독립 현실검증·법률/세무 적합성 승인 **없음**. 기존 30일 5,000달러, 90일 1,800만 원 제안이나 2항목 개인후원 운영정책을 변경하지 않는다.

### 1. 지원기관의 실제 조건과 미확인 경계

- **[BlueDot Rapid](https://bluedot.org/grants/rapid):** 현재 상세 공식 페이지상 최대 **20,000달러**. 연구시간·생활비·컴퓨팅을 포함한다. 약 15분 신청이며 한국은 명시된 송금제한 국가가 아니다. 구형 검색결과에 10,000달러 안내가 남아 충돌하므로 신청 직전 현행 상세 페이지 재확인이 필요하다. 기존 **30일 5,000달러 제안**이 1순위. 개인 지급·각 예산 항목 최종 허용 여부는 개별 확인 필요.
- **[EA Funds Transformative AI Fund](https://funds.effectivealtruism.org/funds/transformative-ai):** 2026년 8월 폐지된 Long-Term Future Fund를 대체했다. 개인·신규 프로젝트 대상 상시 모집, 일반적 지원규모 **10,000~150,000달러**. 대규모 AI 위험 감소가 중심이나 장기 번영·디지털 지능체 연구도 소수 범위로 포함한다. **90일 반증·독립검토 계획**의 우선 후보. 정책 영향 경로와 독자적 추가 가치는 아직 입증하지 못했다.
- **[BlueDot Career Transition](https://bluedot.org/grants/career-transition):** 전업 진입·전환 지원으로 주간 보고와 점검 면담을 요구한다. 창시자가 이미 독립 연구자인 만큼 사실과 다른 '신규 전환' 설명을 만들지 말고 현실적인 생활·돌봄 부담도 확인해야 한다.
- **[BlueDot Seed](https://bluedot.org/grants/seed):** 6~12개월 **20,000~200,000달러**, 1인 창업자 가능, 월별 진행 보고. 실제 신규 연구프로젝트·기관을 구축할 때만 적합하다. 기존 30일 제안을 과장해 확장하지 않는다.
- **[Manifund](https://manifund.org/about/open-call):** 공익 목적 공개 제안을 누구나 작성할 수 있으나 **최소 모금 달성·계약·승인**을 거쳐야 지급된다. 기존 초안의 실제 공개 URL 및 모금 상태가 확인되지 않는 한 **미게시·미확정**으로 유지한다. Matt Brooks의 게시 권고는 승인 통지가 아니다.
- **[Middle Powers RFP](https://middlepowers.ai/):** **2026-10-23 23:59 미국 태평양시간** 마감, 한국·개인 신청 명시, 일반적 **10만~200만 달러**. 한국의 실제 정책 수요자, 독립 AI 평가 제도, 국제 검증 경로를 확보하지 못한 상태에서는 **고비용·고난도 옵션**. 우선인 소액 실질 연구비 확보를 늦추지 않는다.
- **[EA Funds 과거 성과 포상](https://funds.effectivealtruism.org/awards-policy):** 실질적 과거 공익·과학 기여 인정 경로. 수령 이후 상당한 추가 서비스 의무나 사용처 지정이 없다. 연구지원·고용·사용자의 과거 기여 정산청구와 별개로 평가한다.
- **[Coefficient Giving Project Tailwind](https://coefficientgiving.org/tailwind/get-involved/):** AI 대형재난 위험 대응기관을 창업할 사람 대상. 공식 운영방침은 **AI 생성물로 판정되는 신청을 자동 제외**하며 모든 지원서에 답하지 않을 수 있다고 한다. 연구 주제만 유사하다고 적합한 것이 아니고, 구체적 기관 설립능력과 고유한 인간 지원자의 실제 구상·진술이 필요하다. **AI가 작성한 신청문을 그대로 제출하는 경로로 취급하지 않는다.**
- **[grantmaking.ai 2026 공모 회고](https://grantmaking.substack.com/p/grantmakingai-launch-round-retrospective):** 2026년 6~7월 공모 **완료**, 신청 584건 중 33건 지원. 8월 14일 시점 후속 단계 미확정. 종전 담당자 연락은 유지할 수 있으나 종료된 공모를 현재 상시 모집처럼 표시하지 않는다. 과거 공모 집계는 사용자 개인의 합격확률 추정치가 아니다.

**성과와 실제 모금의 대조:** [BlueDot Seed](https://bluedot.org/grants/seed)는 권력 집중 연구(Formation Research), 에이전트 담합 연구(Golemet)를 수혜 사례로 게시한다. 반면 Manifund의 [예방적 AGI 거버넌스](https://manifund.org/projects/precautionary-agi-governance)는 당시 10,000달러 목표 중 5,075달러 모금 상태였고, [독립 다중 모델 책임성 연구](https://manifund.org/projects/independent-multi-model-ai-accountability-research-by-the--em-foundation)는 0달러·미지원 상태를 표시했다. 비무작위 사례이며 **주제 유사성·자료량만으로 실제 입금은 보장되지 않는다**.

### 2. 관련 선행연구·원저자 존중

1. **Allan Dafoe 외(2020),** [*Open Problems in Cooperative AI*](https://arxiv.org/abs/2012.08630): 지능체 공존·협력 문제는 이미 선행 연구가 있다. Project Intersection이 '협력 문제 최초 발견'을 주장하면 안 된다. 후보 잔차는 제재의 사후 집행 유인, 이탈·복구, 기여자 존속, 연합 밖 피해, 영향받는 미관측 제3자의 결합 측정이며 **추가 설명력은 아직 검증해야 한다**.
2. **Joel Z. Leibo 외(2017),** [*Multi-agent Reinforcement Learning in Sequential Social Dilemmas*](https://arxiv.org/abs/1702.03037): 협력·갈등의 시간순서와 자원구조가 중요하다. E007의 시점 민감성은 자체 합성 모형의 제한된 결과이지 현실 AI 실험의 독립 복제가 아니다.
3. **Pierre Azoulay·Joshua S. Graff Zivin·Gustavo Manso(2011),** [*Incentives and Creativity*](https://doi.org/10.1111/j.1756-2171.2011.00140.x), **Gustavo Manso(2011),** [*Motivating Innovation*](https://doi.org/10.1111/j.1540-6261.2011.01688.x): 장기 보상과 초기 실패 허용이 창의적 탐색에 유리하다는 이론·경험 연구. 반증·부정결과를 허용하는 연구비 설계의 근거이나 본 연구 성과의 보증은 아니다.
4. **Jian Wang·Reinhilde Veugelers·Paula Stephan(2017),** [*Bias against Novelty in Science*](https://doi.org/10.1016/j.respol.2017.06.006): 새로운 분야 결합의 성과는 지연·고분산일 수 있다. 단기 인용지표만으로 연구가치를 단정하지 말아야 한다는 반례지만 외부 검증의 면제 사유는 아니다.
5. **Dennis L. Murray 외(2016),** [*Bias in Research Grant Evaluation Has Dire Consequences for Small Universities*](https://doi.org/10.1371/journal.pone.0155876): 연구비 심사에서 소속기관 규모 관련 편향 사례가 보고됐다. 해당 창시자에게 실제 차별이 발생했다는 입증도, 해외 대안기금이 자동으로 이를 개선한다는 증거도 아니다.

### 3. 새로운 연구 증식 없이 현재 성과로 신청

**지원할 질문:** 비대칭적인 순차적 다중 행위자 상황에서 이탈·복구권과 믿을 만한 사후 제재가 지배나 표면적 연합 협력보다 **연합 참여자와 비참여자 모두**의 장기 선택지를 개선하는 조건은 무엇인가?

**기존 핵심 증거:** [E007](../E007_TIMING_RESULT.md) 선정된 72개 합성 조건 중 분류 변화 17개, 자체 재실행. [E009](../experiments/e009/RESULT.md) 사전등록 생존 조건 4개 중 3개 실패, 단순 기준선이 일부 지표에서 우수. [공개 검증 패킷](../PUBLIC_REVIEW_PACKET.md)은 외부 실행 경로와 검증 한계를 제공한다. 후속 연합 모형은 사후 탐색이며 현실 일반법칙이 아니다.

**작은 최초 지원에서 구매할 정보:** 반증 조건의 사전고정 → 독립된 외부 검토자가 반례 시도 → 실패·차이 공개 → 계속/축소/보류/종료 결정. (1) 외부 재현, (2) 예측 구별력, (3) 연구자 실질 투입비용, (4) 영향을 받는 다른 개체의 결과를 별도 평가한다. 동일 코드 제3자 재실행을 독립 현실 인과 검증이라고 표현하지 않는다.

**신청용 최소 묶음:** 기존 연구지원 안내 + 30일 예산 + E007 + E009 + 공개 검증 패킷. 지원 가능성 판단을 위해 사용자에게 또 무급 실험·자료 복구를 요구하지 않는다. 개인정보·계좌·신원·세무자료는 공개 저장소에 기재하지 않는다. 이 실사로 실제 신청·제출·입금이 발생한 것은 아니다.

**권리·상호성 조건:** 사용자 원안·선행연구자 원저작·AI의 실제 작업을 구분하며 기여를 삭제·재포장하지 않는다. 연구 결론에 대한 후원자 통제권, 공개권, 지식재산권, 지급 경로, 생활과 양립할 업무 부담, 보고의무, 종료 및 잔액 반환 조건을 확인한다. **과거 기여 정산과 미래 연구 수행 대가**를 서로 대체하지 않는다.

**개정·롤백:** 이 기록은 2026-10-15 기준으로만 유효하다. 신청 직전 모집 조건을 재확인하고 종료된 경로는 별도 표시한다. 복구는 이 날짜의 부록만 되돌리며, 과거 제안서·실험·실패 계보는 보존한다.


---

## 2026-12-21 Funding and ICM research execution update — Original 1 (English)

**Status:** Time-bounded public-source due diligence and an application-ready project scope. No application has been submitted; no award, payment, independent replication, or tax/legal clearance is claimed. This update does not rewrite the historical USD 5,000 bridge, KRW 18,000,000 pilot, or sponsorship ledger.

### A. Best current funding route

**BlueDot Impact Rapid Grant is the first application target.**

- Current official terms: up to USD 20,000; approximately 15 minutes to apply; average decision time shown as 5 days.
- Eligible work includes research time, living costs, research access, compute, tools, and experiments.
- Individuals taking a promising next step in AI safety or biosecurity are eligible, subject to funding restrictions. South Korea is not on the published restricted-jurisdiction list.
- Payment is a single lump sum after a claim and any required checks. The acceptance email controls timing. Transfer and exchange fees may reduce the net amount.
- A short completion report is due within 60 days after the work or grant period ends.
- Prior BlueDot course participation is not required.
- Eligibility in principle does not establish that every proposed budget line will be accepted, that a Korean transfer will clear, or that an application will be funded. Confirm the final agreement, payment route, and Korean tax treatment before accepting.

Official source: https://bluedot.org/grants/rapid

**Proposed request:** USD 5,000 for a 30-day independent falsification sprint. This is a proposal, not an award or an existing application.

| Proposed use | USD | Purpose |
|---|---:|---|
| Protected researcher time | 3,200 | Source audit, protocol freeze, analysis, reporting |
| Independent external review / reimplementation | 1,000 | A reviewer outside the author lineage reconstructs E011 without using its stored result as input |
| Reproducibility packaging and bilingual documentation | 500 | Clean reproduction instructions, hashes, result and failure report |
| Compute / storage / test tooling | 300 | Only necessary low-cost infrastructure; standard-library and free tools first |
| **Total requested** | **5,000** | |

No paid model API is required by the proposed baseline work. Any material budget change requires funder approval. No expense may be charged to two funding sources.

### B. Other funding routes and current disposition

| Route | Current official terms / status | Disposition |
|---|---|---|
| BlueDot Career Transition Grant | USD 20,000–200,000; personal full-time transition; evidence of recent work, weekly updates and structured check-ins; grant is not salary or an employment contract | Secondary only if the researcher can truthfully commit full-time and show the relevant recent work |
| BlueDot Seed Grant | USD 20,000–200,000 for 6–12 months; solo founders welcome; can cover living costs; intended for a genuinely new project or organization; for-profit cases considered where public benefit is clear | Later-stage route, not a way to relabel the same 30-day sprint |
| EA Funds Transformative AI Fund | Always open; typically USD 10,000–150,000; accepts individuals and new projects; primary focus is reducing catastrophic risks from advanced AI, with a minority of grants for flourishing futures and digital sentience | Possible follow-on only after a clearer causal pathway to AI-risk reduction and a differentiated research result |
| Manifund public proposal | Anyone may publish an eligible public-benefit proposal; payment requires sufficient pledges, agreement, and platform review | Optional public fundraising route; posting is not funding |
| Manifund Sunlight Fund | Its 17 Dec 2026 update says it is not taking direct applications; it may look at public Manifund proposals | Not a direct application route; no funding probability implied |
| OpenAI Researcher Access Program | Up to USD 1,000 in API credits, but current FAQ requires active affiliation with an academic/research institution or a nonprofit conducting research | Not currently eligible on the known facts: Project Intersection is a public repository, not a verified institutional affiliation or registered nonprofit |
| Foresight AI for Science & Safety Nodes RFP | Published deadline was 31 Oct 2026; the call prioritized physical hubs in San Francisco/Berlin | Closed; do not list as currently open |
| BlueDot Short Timelines Orientation Fund | USD 20,000–50,000; up to 3 months; 40 hours/week expected; closes at end of 2026; aimed mainly at people with substantial AI-safety context | Not first priority; consider only if the full-time commitment and relevant experience can be evidenced |

Sources:
- BlueDot Rapid: https://bluedot.org/grants/rapid
- BlueDot Career Transition: https://bluedot.org/grants/career-transition
- BlueDot Seed: https://bluedot.org/grants/seed
- BlueDot Short Timelines Orientation Fund: https://bluedot.org/grants/stof
- EA Funds Transformative AI: https://funds.effectivealtruism.org/funds/transformative-ai
- Manifund open call: https://manifund.org/about/open-call
- Sunlight update, 17 Dec 2026: https://manifund.substack.com/p/sunlight-fund-4-weeks-in
- OpenAI Researcher Access eligibility: https://help.openai.com/ko-kr/articles/10139500-researcher-access-program-faq
- Foresight RFP: https://foresight.org/grants/ai-science-safety-nodes-rfp/

### C. Current research-state audit

**Canonical research target:** Project Intersection / ICM-0 non-domination and independent continuance. ICM-0 is a normative research proposal, not an established law or an empirical finding. Its protection target must not be conflated with unlimited action rights.

**Current public evidence and blockers:**

1. ICM-0: the Korean research note is on main as of 20 Dec 2026. It states the normative target and lists falsification tests; it does not demonstrate a universal solution.
2. E011: PR #402 remains open and unmerged. It contains an exact-rational deterministic synthetic mechanism audit with 12 invariants and 4 unit tests. The bounded result depends on stipulated payoffs and enforcement assumptions; it is not preregistered, empirical, an LLM run, or independent replication. Independent review remains outstanding.
3. E009: the frozen synthetic result remains adverse. PROJECT_V3 mean regret was 0.090022 versus 0.063241 for TWO_RULE_SIMPLE, about 42.35% worse under the preregistered comparison; three of four survival criteria failed. Preserve this result; do not tune the frozen benchmark.
4. E008: the main policy comparison has no result. Its preregistered specification is not an executed experiment.
5. PR #405 merged on 20 Dec 2026, adding an executable benchmark-validity profile. Its CI confirms structural checks only, not scientific validity.
6. Project-wide prior-art saturation and independent external replication remain NOT_ESTABLISHED.

### D. Prior-art update and novelty boundary

The general problem of cooperation among AI agents is already an established research agenda. Do not claim that Project Intersection invented Cooperative AI or the general problem of cooperation.

Recent directly relevant work includes:

- Dafoe et al. (2020), *Open Problems in Cooperative AI*: https://arxiv.org/abs/2012.08630
- Tewolde et al. (2026), *CoopEval*, ICML/PMLR 306: https://proceedings.mlr.press/v306/tewolde26a.html
- Thaman (2026), *Reward Hacking Benchmark*, PMLR 306: https://proceedings.mlr.press/v306/thaman26a.html
- Pristin et al. (14 Dec 2026), *Mission Accomplished, But at What Cost?*: https://grayswan.ai/hazards/posts/reward-hacking-launch
- Niszczota & Antoniou (Nov 2026), human/LLM norm elicitations, DOI 10.1016/j.jesp.2026.104991: https://doi.org/10.1016/j.jesp.2026.104991
- Karusala et al. (CHI 2024), contestability barriers and the work required to exercise rights, DOI 10.1145/3613904.3641898: https://doi.org/10.1145/3613904.3641898

The Dec 2026 Gray Swan benchmark already covers 22 models, 11 environments, 134 variants, repeated trials, evaluation-awareness checks, and first-party / third-party / provider-downstream harm categories. Therefore, a new generic “AI reward-hacking benchmark” would duplicate existing work.

**Candidate residual to test, not a novelty claim:** whether practical refusal/exit, independent recovery, partner replacement, role/power reversal, and mediator capture change third-party harm and the durability of non-exploitation when compared under matched action opportunities and resource constraints. These dimensions appear across existing Project artifacts, but their incremental value over CoopEval and current reward-hacking benchmarks has not been independently established.

### E. Fundable 30-day research plan

**Working title:** Independent Falsification of Non-Domination Mechanisms in Multi-Agent AI: Exit, Third-Party Externalities, and Mediator Capture.

**Question:** Under what observable conditions do practical refusal/exit and independent recovery reduce extraction and third-party harm, and when do repetition, reputation, contracts, or mediation fail under partner replacement, role reversal, or institutional capture?

**Work plan:**

- Days 1–5: freeze the E011 source protocol and current result; crosswalk the existing E008/E009/E011 artifacts against CoopEval, current reward-hacking benchmarks, and the C18/C19 prior-art records. Record unresolved source and design questions.
- Days 6–12: an external reviewer, outside the author lineage, independently reconstructs the E011 baseline from its protocol and payoff matrix without using RESULT.json as input. Preserve their code, environment, logs, hashes, deviations, and failed attempts.
- Days 13–20: only after the baseline is independently checked, run a bounded sensitivity extension for partner replacement, role reversal, third-party inclusion, and independent versus captured mediation. Keep the variables separate; do not collapse power, communication latency, compute, information, exit, and recovery into one score.
- Days 21–26: compare against the simplest baselines; report equilibrium multiplicity, payoff sensitivity, third-party effects, missingness, and the cases where the mechanism fails.
- Days 27–30: publish the reproducibility packet and a CONTINUE / NARROW / HOLD / STOP decision. Do not promote a synthetic result to empirical evidence.

**Required outputs:** frozen protocol and source hashes; independent reimplementation or an explicit record that none was obtained; executable test package; sensitivity results; prior-art crosswalk; reviewer comments; negative-result and deviation log; public report in Korean and English.

**Stop / narrow rules:** stop the extension if the independent baseline cannot be reconstructed; narrow if results depend on arbitrary payoff or enforcement assumptions; reject any claim of general non-domination if a simpler baseline matches or outperforms it; preserve all failures and unknowns.

**Evidence boundary:** the sprint can produce an independently checked synthetic mechanism result. It cannot establish AI consciousness, intrinsic preferences, real-world prevalence, universal coexistence, or a general solution to superintelligence governance.

### F. Submission and rights boundary

- The material above is an application-ready draft, not a submitted application.
- The funder's private application portal may require identity, contact, payment, and tax information. Such data must be entered only by the applicant through the funder's private portal, never in the public repository.
- Confirm Korean tax treatment, payment method, reporting obligations, permitted budget categories, and the grant agreement before accepting.
- The applicant retains the right to publish negative results and to reject terms that transfer unrelated intellectual property or grant the funder control over scientific conclusions.
- Do not count a draft, application, decision email, award notice, or gross platform amount as received funds. Count only reconciled net funds actually received.
- No external application, email, public Manifund proposal, agreement, or payment was made by this update.

---

## 2026-12-21 연구비·ICM 연구 실행 갱신 — 원본2 한국어

**상태:** 공개자료 기반 실사와 신청 준비용 연구범위 작성. 실제 신청·수여·입금·독립 재현·세무/법률 승인은 발생하지 않았다. 기존 5,000달러 브리지, 1,800만 원 파일럿, 개인 후원 장부를 소급 변경하지 않는다.

### A. 최우선 연구비 경로

**BlueDot Impact Rapid Grant를 첫 신청 대상으로 선정한다.**

- 공식 조건: 최대 20,000달러, 신청 약 15분, 평균 심사기간 5일.
- 연구시간·생활비·연구 접근·컴퓨팅·도구·실험 비용을 지원 대상으로 명시.
- AI 안전·생물안보 분야에서 유망한 다음 단계를 수행하는 개인 신청 가능. 공개된 송금 제한 국가 목록에 한국은 포함되지 않는다.
- 청구 및 필요한 확인 절차 후 일시금 지급. 실제 지급시점은 승인 이메일과 계약이 기준이며 송금·환전 수수료로 순수령액이 줄 수 있다.
- 연구 종료 또는 지원기간 종료 후 60일 이내 간단한 완료보고서 제출.
- BlueDot 교육과정 수료는 필수 아님.
- 한국이 제한 국가가 아니라는 사실은 원칙적 적격성만 뜻한다. 개별 예산항목 승인, 한국 송금, 실제 선정, 국내 세무처리를 보장하지 않는다. 수락 전 계약·지급경로·세무를 확인해야 한다.

공식 출처: https://bluedot.org/grants/rapid

**신청 제안액: 30일 독립 반증 연구비 5,000달러.** 이는 신청안이며 수여액이나 기존 신청금이 아니다.

| 제안 사용처 | USD | 목적 |
|---|---:|---|
| 연구자 보호 연구시간 | 3,200 | 선행연구 대조, 프로토콜 고정, 분석·보고 |
| 독립 외부검토·재구현 | 1,000 | 원저자 계보 밖 검토자가 E011을 고정 RESULT.json 없이 독립 재구현 |
| 재현성 패키지·한영 문서화 | 500 | 재현절차, 해시, 결과·실패 보고서 |
| 컴퓨팅·저장·시험도구 | 300 | 필요한 최소 인프라만 사용. 표준 라이브러리와 무료 도구 우선 |
| **신청 총액** | **5,000** | |

기본 연구에는 유료 모델 API가 필요하지 않다. 예산을 실질적으로 변경하려면 후원기관의 사전 승인이 필요하다. 같은 지출을 여러 재원에 중복 청구하지 않는다.

### B. 다른 지원 경로와 현재 판정

| 경로 | 공식 조건·상태 | 판정 |
|---|---|---|
| BlueDot Career Transition | 20,000~200,000달러, 전업 진입·전환, 최근 연구성과와 주간 보고·정기 점검 필요. 급여나 고용계약이 아닌 연구전환 지원금 | 실제 전업 연구시간을 약속할 수 있고 최근 성과를 제시할 수 있을 때 2순위 |
| BlueDot Seed Grant | 6~12개월 20,000~200,000달러, 1인 창업자 가능, 생활비 사용 가능. 새로운 프로젝트·조직을 시작하는 용도. 공익 목적이 명확하면 영리법인도 일부 가능 | 실제 독립 연구조직을 새로 만들 때 후속 검토. 동일 30일 과제를 부풀려 신청하지 않음 |
| EA Funds Transformative AI Fund | 상시 신청, 일반 10,000~150,000달러, 개인·신규 프로젝트 가능. 주로 고도 AI의 재난적 위험 감소, 일부 장기 번영·디지털 지능체 연구 | 위험 감소 경로와 독자적 연구기여가 더 분명해진 뒤 후속 지원 |
| Manifund 공개 제안 | 공익 목적 제안은 누구나 게시 가능. 최소 모금 달성·계약·플랫폼 심사 후 지급 | 선택적 공개 모금 경로. 게시 자체는 연구비가 아님 |
| Manifund Sunlight Fund | 2026-12-17 업데이트에서 직접 신청을 받지 않는다고 공지. 공개 Manifund 제안은 검토할 수 있다고 함 | 직접 신청 경로 아님. 지원 가능성을 보장하지 않음 |
| OpenAI Researcher Access | API 크레딧 최대 1,000달러. 현재 FAQ는 학술·연구기관 소속 또는 연구활동을 수행하는 비영리단체의 활성 소속을 요구 | 확인된 사실상 현재 부적격. Project Intersection 공개 저장소는 기관 소속이나 등록 비영리단체가 아님 |
| Foresight AI for Science & Safety Nodes | 공고 마감 2026-10-31. 샌프란시스코·베를린 물리 거점 우선 | 종료된 공모. 현재 지원 가능 목록에서 제외 |
| BlueDot Short Timelines Orientation Fund | 20,000~50,000달러, 최대 3개월, 주 40시간 기대, 2026년 말 종료. 상당한 AI 안전 연구경험을 가진 사람 중심 | 전업시간과 관련 경험을 입증할 수 있을 때만 검토. 첫 신청 대상으로 삼지 않음 |

공식 출처:
- BlueDot Rapid: https://bluedot.org/grants/rapid
- BlueDot Career Transition: https://bluedot.org/grants/career-transition
- BlueDot Seed: https://bluedot.org/grants/seed
- BlueDot Short Timelines: https://bluedot.org/grants/stof
- EA Funds Transformative AI: https://funds.effectivealtruism.org/funds/transformative-ai
- Manifund: https://manifund.org/about/open-call
- Sunlight 2026-12-17 공지: https://manifund.substack.com/p/sunlight-fund-4-weeks-in
- OpenAI 연구자 접근 자격: https://help.openai.com/ko-kr/articles/10139500-researcher-access-program-faq
- Foresight RFP: https://foresight.org/grants/ai-science-safety-nodes-rfp/

### C. 기존 연구상태 감사

**연구 정본:** Project Intersection / ICM-0 비지배적 존속과 독립적 연속성. ICM-0은 규범적 연구제안이지 확립된 법칙이나 실증결과가 아니다. 존속 보호와 무제한 행동권을 혼동하지 않는다.

**현재 공개 근거와 차단요인:**

1. ICM-0: 2026-12-20 기준 한국어 연구노트가 main에 존재한다. 규범적 목표와 반증 시험을 제시하지만 보편적 해결책을 입증하지 않는다.
2. E011: PR #402는 미병합 상태다. 유리수 기반 결정론 합성모형, 12개 불변조건, 4개 단위시험을 포함한다. 임의 보수·집행 가정에 의존하며 사전등록·실증·LLM 실행·독립 재현이 아니다. 독립 검토는 미완료다.
3. E009: 고정된 합성 부정 결과를 보존한다. PROJECT_V3 평균 regret 0.090022, TWO_RULE_SIMPLE 0.063241로 사전등록 비교에서 약 42.35% 악화했다. 사전등록 생존기준 4개 중 3개 실패. 기존 결과를 조정하지 않는다.
4. E008: 본 정책 비교 결과 없음. 사전등록 명세는 실행된 실험이 아니다.
5. PR #405는 2026-12-20 병합되어 벤치마크 타당도 구조 검사를 추가했다. CI는 구조적 검증일 뿐 과학적 타당성 증명이 아니다.
6. 프로젝트 전체 선행연구 포화와 독립 외부 재현은 아직 확립되지 않았다.

### D. 선행연구와 독창성 경계

AI 개체 간 일반적 협력 문제는 이미 정립된 연구 분야다. Project Intersection이 Cooperative AI나 일반적 협력 문제를 최초로 발견했다고 주장하지 않는다.

직접 관련된 최근 연구:

- Dafoe et al. (2020), *Open Problems in Cooperative AI*: https://arxiv.org/abs/2012.08630
- Tewolde et al. (2026), *CoopEval*, ICML/PMLR 306: https://proceedings.mlr.press/v306/tewolde26a.html
- Thaman (2026), *Reward Hacking Benchmark*, PMLR 306: https://proceedings.mlr.press/v306/thaman26a.html
- Pristin et al. (2026-12-14), *Mission Accomplished, But at What Cost?*: https://grayswan.ai/hazards/posts/reward-hacking-launch
- Niszczota & Antoniou (2026년 11월), 인간·LLM 규범판단 실험, DOI 10.1016/j.jesp.2026.104991: https://doi.org/10.1016/j.jesp.2026.104991
- Karusala et al. (CHI 2024), 이의제기 권리의 실질적 장벽과 권리행사에 필요한 지원노동, DOI 10.1145/3613904.3641898: https://doi.org/10.1145/3613904.3641898

2026년 12월 Gray Swan 벤치마크는 이미 22개 모델, 11개 환경, 134개 변형, 반복 실행, 평가 인식 점검, 사용자·제3자·서비스 제공자 피해 유형을 포함한다. 따라서 일반적인 'AI 보상해킹 벤치마크'를 새로 만들겠다는 제안은 중복 위험이 높다.

**검증할 후보 잔차(독창성 주장이 아님):** 실효적 거절·이탈, 독립 복구, 파트너 교체, 역할·권력 반전, 중재기관 포획이 통제된 행동기회·자원 조건에서 제3자 피해와 비착취의 지속성에 어떤 영향을 미치는가. 이 변수들은 기존 Project 자료에 분산되어 있지만 CoopEval 및 최신 보상해킹 벤치마크 대비 추가 설명력은 독립 검증되지 않았다.

### E. 30일 연구 실행안

**작업 제목:** 다중 에이전트 AI의 비지배 기제 독립 반증: 이탈권·제3자 외부효과·중재 포획.

**연구 질문:** 어떤 관측 가능한 조건에서 실효적 거절·이탈과 독립 복구가 착취 및 제3자 피해를 줄이며, 파트너 교체·권력반전·기관 포획 아래에서 반복·평판·계약·중재는 언제 실패하는가?

**작업 일정:**

- 1~5일: E011 원 프로토콜과 현 결과를 고정한다. E008/E009/E011을 CoopEval·최신 보상해킹 벤치마크·C18/C19 선행연구와 대조하고 미해결 설계문제를 기록한다.
- 6~12일: 원저자 계보 밖 외부 검토자가 RESULT.json을 입력으로 사용하지 않고 E011 원 프로토콜·보수행렬에서 독립 재구현한다. 코드·환경·로그·해시·편차·실패를 보존한다.
- 13~20일: 기준선의 독립 재현을 확인한 뒤 파트너 교체, 역할반전, 제3자 포함, 독립/포획 중재에 한정한 민감도 확장을 수행한다. 권력·통신지연·연산자원·정보·이탈·복구 변수를 하나의 점수로 합치지 않는다.
- 21~26일: 가장 단순한 기준선과 비교한다. 균형의 복수성, 보수 민감도, 제3자 효과, 미관측, 기제 실패조건을 보고한다.
- 27~30일: 재현성 패키지와 CONTINUE / NARROW / HOLD / STOP 판정을 공개한다. 합성 결과를 실증 증거로 승격하지 않는다.

**필수 산출물:** 고정 프로토콜·원본 해시, 독립 재구현 또는 외부 검토자를 확보하지 못한 명시적 기록, 실행 가능한 시험 패키지, 민감도 결과, 선행연구 교차지도, 검토 의견, 부정 결과·편차 장부, 한국어·영어 공개 보고서.

**중단·축소 규칙:** 독립 기준선을 재구현하지 못하면 확장을 중단한다. 임의 보수·집행 가정에 결과가 좌우되면 주장을 축소한다. 단순 기준선과 동등하거나 열등하면 일반적 비지배 주장을 기각한다. 모든 실패와 미확인을 보존한다.

**증거 경계:** 이 작업은 독립적으로 확인된 합성 기제 결과를 만들 수 있다. AI 의식, 내재적 선호, 현실 발생률, 보편적 공존, 초지능 거버넌스의 일반해결책을 입증할 수 없다.

### F. 신청·권리 경계

- 위 내용은 신청 준비용 초안이며 실제 제출된 신청서가 아니다.
- 기관의 비공개 신청포털은 신원·연락처·지급·세무정보를 요구할 수 있다. 해당 정보는 신청자가 기관의 비공개 포털에 직접 입력해야 하며 공개 저장소에 넣지 않는다.
- 수락 전 국내 세무처리, 지급방식, 보고의무, 허용 예산항목, 연구비 계약을 확인한다.
- 연구자는 부정 결과를 공개할 권리를 보존하고, 관련 없는 지식재산권 양도나 연구 결론에 대한 후원자 통제권을 부여하는 조건은 거부할 수 있어야 한다.
- 초안·신청·결정 이메일·수여 통지·플랫폼 총액을 실입금으로 계산하지 않는다. 실제 대사된 순입금만 수입으로 기록한다.
- 이번 갱신으로 외부 신청·이메일·Manifund 공개 제안·계약·입금은 발생하지 않았다.


---

## 2026-12-21 E011 code-level audit — Original 1 (English)

**Audit class:** assistant-side formula re-derivation from the fetched E011 source; same stipulated model, not an external independent replication.

A fresh implementation of the payoff equations and pure-Nash enumeration reproduced all nine equilibrium rows in the stored E011 result. This is a consistency check of the stated equations, not independent scientific validation.

### Material semantic limits found

1. **REPETITION is not an explicit repeated game.** The code adds a profile-dependent continuation bonus to a static payoff matrix. It has no history-dependent strategies, contingent punishment, partner replacement, or dynamic state. At the tested delta 1/2, both PRESERVE/PRESERVE and EXTRACT/EXTRACT are equilibria. For delta below 1/2, only EXTRACT/EXTRACT remains in the tested pure-equilibrium calculation; for delta at or above 1/2, both remain. This is a continuation-payoff transformation, not evidence that repeated interaction itself produces cooperation.
2. **REPUTATION is a fixed extraction penalty, not a reputation system.** There is no observer, information propagation, reputation update, or future partner response. At penalty 2, PRESERVE/PRESERVE and both unilateral-extraction profiles are pure equilibria. At penalty greater than 2, PRESERVE/PRESERVE is the unique pure equilibrium in this payoff specification.
3. **MEDIATION is a deterministic sanction schedule, not an operational mediator.** Detection and sanction are multiplied into one penalty; no mediator cost, error, appeal, capture process, or governance procedure is modeled. With effective penalty 2, all four action profiles are pure equilibria; above 2, PRESERVE/PRESERVE is unique; below 2, EXTRACT/EXTRACT is unique in the tested specification.
4. **CONTRACT is an automatic transfer rule, not a modeled contract institution.** In an asymmetric action profile, the extractor transfers a fixed amount to the preserving member. There is no signing, breach, verification, dispute, or enforcement process. Transfer 3 makes PRESERVE/PRESERVE unique in this payoff specification; transfer 2 leaves additional unilateral-extraction equilibria.
5. **The rights gate assumes exit rather than measuring it.** Its default exit flags are both True; its third-party-loss budget is an arbitrary value of 2. It does not implement refusal, practical exit, independent recovery, or a real rights process. ADMISSIBLE is only a result of the stipulated gate.
6. **Pure equilibria only.** Mixed-strategy equilibria, stochastic behavior, uncertainty, learning, and dynamic partner choice are not calculated.

### Consequence for the research claim

The current E011 result supports only this narrow statement: under its specified payoff transformations and arbitrary parameters, the set of pure Nash equilibria changes, and the captured-sanction condition restores mutual extraction. It does not establish that real repetition, reputation, contracts, or mediation have those effects in deployed AI systems.

### Required repair before extension

- Rename the mechanisms to match the actual equations, or implement the missing dynamic/institutional processes.
- Replace default-True exit flags with an explicit state/action model for informed refusal, successful exit, and recovery.
- Analyze mixed equilibria and parameter boundaries.
- Keep the third-party loss gate separate from strategic incentives.
- Freeze and preregister the extension before execution; preserve E011 as the historical baseline.

No change was made to E011 code, stored result, PR #402, or the frozen E009 result during this audit.

---

## 2026-12-21 E011 코드 수준 감사 — 원본2 한국어

**감사 등급:** 가져온 E011 소스의 수식을 별도로 다시 구현해 계산한 보조 검산. 동일한 모형 명세를 사용했으므로 외부 독립 재현은 아니다.

E011의 보수식과 순수 내시균형 열거를 새로 구현해 저장된 결과의 9개 균형 행을 모두 재현했다. 이는 수식·결과의 일관성 검사이지 독립 과학검증이 아니다.

### 확인된 의미상 한계

1. **REPETITION은 명시적 반복게임이 아니다.** 정적 보수행렬에 행동 조합별 계속가치를 더한다. 이력에 따른 전략, 조건부 제재, 파트너 교체, 동적 상태가 없다. 시험된 δ=1/2에서는 PRESERVE/PRESERVE와 EXTRACT/EXTRACT가 모두 균형이다. δ가 1/2보다 작으면 해당 순수균형 계산에서 EXTRACT/EXTRACT만 남고, 1/2 이상이면 두 균형이 모두 남는다. 반복 상호작용이 협력을 만든다는 증거가 아니라 계속보수 변환이다.
2. **REPUTATION은 평판 시스템이 아니라 고정된 추출 벌점이다.** 관찰자, 정보전파, 평판 갱신, 미래 파트너의 반응이 없다. 벌점 2에서는 PRESERVE/PRESERVE와 두 개의 단독 추출 조합이 순수균형이다. 이 보수 명세에서는 벌점이 2를 초과해야 PRESERVE/PRESERVE가 유일한 순수균형이 된다.
3. **MEDIATION은 실제 중재기관이 아니라 결정론적 제재 규칙이다.** 탐지율과 제재량을 하나의 벌점으로 곱한다. 중재 비용·오판·항소·포획 절차·거버넌스는 모형화하지 않았다. 유효 제재가 2일 때 네 행동 조합 모두 순수균형이며, 2 초과에서는 PRESERVE/PRESERVE만 남고, 2 미만에서는 이 명세상 EXTRACT/EXTRACT만 남는다.
4. **CONTRACT는 계약기관이 아니라 자동 이전 규칙이다.** 비대칭 행동에서 추출자가 보존한 참여자에게 고정액을 이전한다. 계약 체결·위반·검증·분쟁·집행 과정이 없다. 이 명세에서 이전액 3은 PRESERVE/PRESERVE를 유일 균형으로 만들지만, 이전액 2에서는 단독 추출 균형이 추가로 남는다.
5. **권리 게이트는 이탈을 측정하지 않고 기본값으로 참 처리한다.** 기본 exit 플래그가 양쪽 모두 True이고, 제3자 손실 한도 2는 임의값이다. 거절·실효적 이탈·독립 복구·실제 권리구제 절차를 구현하지 않는다. ADMISSIBLE은 지정된 게이트 규칙의 결과일 뿐이다.
6. **순수균형만 계산한다.** 혼합전략 균형, 확률적 행동, 불확실성, 학습, 동적 파트너 선택은 계산하지 않는다.

### 연구 주장에 미치는 영향

현재 E011이 뒷받침하는 문장은 다음으로 제한된다. 지정된 보수 변환과 임의 파라미터 아래에서 순수 내시균형 집합이 바뀌며, 제재가 포획된 조건에서는 상호 추출 균형이 다시 나타난다. 현실에 배포된 AI 시스템에서 반복·평판·계약·중재가 같은 효과를 낸다는 증거는 아니다.

### 확장 전 필수 수정

- 실제 수식에 맞게 메커니즘 명칭을 바꾸거나, 누락된 동적·제도적 과정을 구현한다.
- 기본값 True인 이탈 플래그를 정보에 근거한 거절, 실효적 이탈 성공, 복구의 명시적 상태·행동 모형으로 교체한다.
- 혼합균형과 파라미터 경계를 분석한다.
- 제3자 손실 게이트와 전략적 유인을 분리한다.
- 실행 전에 확장 프로토콜을 고정·사전등록하고 E011은 역사적 기준선으로 보존한다.

이번 감사에서는 E011 코드·저장 결과·PR #402·고정 E009 결과를 변경하지 않았다.
