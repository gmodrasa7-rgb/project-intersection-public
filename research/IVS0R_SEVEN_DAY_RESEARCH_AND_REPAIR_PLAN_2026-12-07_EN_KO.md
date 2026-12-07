# Project Intersection — Seven-Day Research, Audit and Repair Plan v0.1 — Original 1 English
# Project Intersection — 7일 연구·감사·개선 계획 v0.1 — 원본2 한국어

**Checkpoint:** 2026-12-07 (KST)  
**Baseline:** `main` = `73eafffdb1e7f9f0242ac8c3f359efc9dfcfa3a1`  
**Working branch:** `research/ivs0r-weekly-audit-20261207`  
**Status:** INITIAL REPOSITORY READ / RESEARCH PLAN — NOT A COMPLETED AUDIT, NOT A MERGE  
**Purpose:** Improve reproducibility, evidence integrity, failure recovery, research continuity and reviewer usability without silently changing scientific conclusions or promoting unverified claims.

## 1. Executive boundary

This checkpoint confirms that the public repository's current `main` is commit `73eafffdb1e7f9f0242ac8c3f359efc9dfcfa3a1`. The latest commit title is “Pin Actions and enforce prior-art state consistency”. It pins Actions by immutable commit SHA, reopens project-wide prior-art saturation as `NOT_ESTABLISHED`, and adds fail-closed state-consistency and PI-FLR replay-coverage checks.

The repository's current purpose state (2026-12-06) explicitly records:
- independent external scientific replication: `NOT_ESTABLISHED`;
- general ICM real-world validation: `NOT_ESTABLISHED`;
- project-wide first-order prior-art saturation: `NOT_ESTABLISHED`;
- blind field validation: `PENDING`;
- next discriminating work: E007 clean-room/external rerun, blind detector validation on public time series, and founder-removal public-capsule recovery test.

These are governing boundaries, not defects to be “fixed” by changing labels. The work must improve the evidence needed to resolve them.

## 2. First-pass findings (observed vs unresolved)

### F-01 — A strong new fail-closed foundation exists (OBSERVED)
Commit `73eafff` adds `tools/check_research_state_consistency.py`, `tests/test_research_state_consistency.py`, and PI-FLR replay-gate integration. The state checker correctly says it validates metadata agreement only and does not certify literature search or scientific truth. The replay gate uses an allowlisted set of real commands, avoids `shell=True`, and blocks when required checks fail.

**Next test:** execute the exact current-main workflow and mutation suite from a clean checkout; inspect path coverage, deleted/renamed paths, missing baselines, and whether all material changes map to executable checks. A fake subprocess test is orchestration evidence, not proof that every real check passes.

### F-02 — E009 source lineage requires a byte-exact reconciliation (OPEN / HIGH)
Current main's `experiments/e009/RESULT.json` has blob SHA `c1c610297eaf3aab0ffeb9b2a59b9e520c40af58`. Its visible fields report:
- `PROJECT_V3.mean_regret = 0.10201619373138494`;
- `MINIMAL_4VAR.mean_regret = 0.06580591113709758`;
- `TWO_RULE_SIMPLE.mean_regret = 0.044823723717872924`;
- `case_count = 32`, and `n = 9648` per policy in the displayed base diagnostic;
- `project_v3_vs_best_simple_regret_improvement = -0.42348132449545167`.

The current `EXECUTION_RECEIPT.json` (blob SHA `86e4772b2a6fafbb2ec50c5112e1886b09641c52`) identifies an earlier executable-spec commit `c36ba8e...`, records `PROJECT_V3_RESIDUAL_SURVIVES_FALSE`, and explicitly says synthetic project rerun only / no independent validation. Existing E009 explanatory material in the repository has also documented other numeric summaries (including 42.35% worse regret and 3,200 distinct decisions under a different audit framing).

**Finding:** the visible artifacts represent different reported metric/run framings or versions. This is a reconciliation requirement, not proof of data corruption. Do not combine the numbers, silently overwrite historical results, or infer which is canonical until the full history, hashes, generating code, receipt and report are compared byte-for-byte and semantically.

**Required resolution:** create a versioned source-of-truth map for each E009 run; tie each RESULT file to exact executable spec commit, benchmark blob/hash, command, environment, seed, denominator/unit, output hash and interpretation; preserve superseded results as immutable historical records; add a fail-closed consistency test that rejects ambiguous active-result pointers.

### F-03 — Promotion governance remains a live audit target (OPEN / PRIOR ISSUE)
Issue #359 records a 2026-10-24 audit in which the ruleset reportedly lacked required approvals and required CI checks. This is historical issue evidence, not proof of today's active ruleset. Re-query current ruleset/branch protection and test effective enforcement. GitHub supports required approving reviews and required status checks, but the actual repository configuration must be inspected before any conclusion or change.

**Required resolution:** publish a current dated ruleset readback; identify bypass actors, required status contexts, review count, code-owner and last-push approval settings; verify enforcement using a safe test PR. Do not weaken protection or merge this research branch automatically.

### F-04 — README/language guard drift remains a known regression candidate
Issue #344 documents a mismatch between the bilingual progressive README structure and older L0/language validators. The current main contains later changes, so issue state must be rechecked against exact current files and workflows. Do not solve a red check by removing semantic constraints or hiding adverse evidence.

### F-05 — PI-FLR case evidence must remain properly bounded
Issue #364 documents a context-reversal example, but explicitly says the event is a summary of a private conversation, not a publicly independently verifiable transcript. Keep it as an attributed case report and synthetic regression target; do not claim model-weight retraining or proven recurrence reduction.

### F-06 — PR #369, #382 and #383 are open but not current-main rebased (OBSERVED)
Direct issue/PR readbacks on 2026-12-07:
- **#369** is open and draft. Its body records a November 2026 fix for unmapped material paths, successful CI at its historical head `9879e7f...`, while C1 identification and real-world recurrence reduction remain HOLD. Comparing that head with current main `73eafff...` reports `diverged`, 2 commits ahead / 1 behind, with shared base `e81e665...`. Its historical CI does not validate the current combined tree.
- **#382** is open and non-draft. It changes exactly README and the PI-RISE v0.2 manifest; the body preserves the E009 adverse result, E008 no-result and E007 bounded result. Its historical head `29760f7...` is likewise `diverged`, 2 ahead / 1 behind current main, shared base `e81e665...`. Its body explicitly says current-head CI confirmation was pending. Retest after safe rebase/retarget is required.
- **#383** is open and draft. Its body says E035/E036 definitions were not located, no executable benchmark/CI/independent replication/empirical result was claimed, and literature saturation was not verified. The associated branch `research/goal-integrity-self-modification-cycle01-20261127` exists; branch comparison against current main is recorded separately below when its commit graph is inspected.

**Disposition:** preserve all three; no merge. Rebase/retarget and retest must be a separate, exact-head operation with a fresh SHA and diff review.

### F-07 — Concurrent PR lineage and E009 metric boundary\nThe current README/PR #382 retains the historical 42.35% adverse E009 summary, while current-main `RESULT.json` displays another set of regret values and `n=9648`. These may refer to different runs/versions. The merge-base/divergence evidence for #369/#382 shows why old passing checks cannot be treated as current-main verification. Do not close the discrepancy by copying a number from one artifact into another.\n\n## 3. Seven-day work sequence

Each day ends with a saved checkpoint containing source SHAs, executed commands, exact outputs, failures, unknowns and next actions. No task is marked complete from an AI assertion alone.

| Day | Work package | Required output | Acceptance gate |
|---|---|---|---|
| 1 — Dec 7 | Canonical state recovery; branch/PR/commit/Actions inventory; prior failures and unresolved IDs | Frozen inventory, SHA map, issue/PR ledger | Main SHA and every cited PR/branch/head are read back; inaccessible items marked UNKNOWN |
| 2 — Dec 8 | E009 and experiment evidence reconciliation; E007/E008/E010 boundary review | Run-to-result provenance graph; denominator and hash audit | Every active numeric claim maps to one exact run; conflicting historical values remain preserved |
| 3 — Dec 9 | PI-FLR / PI-RISE / PI-RAMP / PI-PACD / IVS-0R integration audit | Cross-component interface and ownership matrix | No duplicate IDs/terms, missing links, silent state promotion or role conflation |
| 4 — Dec 10 | Workflow, Actions pinning, replay coverage, language/README and navigation regression | Clean-checkout test matrix and mutation report | Real tests executed; every failed or untested path reported; CI scope not overstated |
| 5 — Dec 11 | Independent prior-art search for highest-impact unresolved claims | Deduplicated primary-source ledger, rival explanations, search-coverage record | Original sources inspected; two documented rounds only permit topic-specific operational saturation |
| 6 — Dec 12 | Minimal repairs and new regression tests on isolated branches | Small scoped commits / draft PRs with before-after evidence | No change to scientific outcome without new evidence; negative controls and rollback retained |
| 7 — Dec 13–14 | Independent adversarial review, recovery rehearsal, final versioned report | Audit receipt, residual-risk register, release recommendation | Exact SHA readback, reproducible commands, independent reviewer status, HOLD/PASS/FAIL per gate |

## 4. Research priorities and explicit falsification

1. **E009 complexity and outcome:** compare the full Project-v3 architecture against `TWO_RULE_SIMPLE`, `SECURITY_BOUNDED`, and `MINIMAL_4VAR` on frozen and held-out scenarios. A more complex design is rejected or narrowed if it does not reliably improve predeclared outcomes or if added variables increase evaluator discretion without measurable gain.
2. **E007 external reproducibility:** an outside implementer must build from the public protocol without reusing Project code or private context. Project CI reruns do not count as external replication.
3. **E008 executability:** preserve `HOLD / NO MAIN SCORING RESULT` until all action-level definitions, outcomes, scoring and missingness rules are executable and independently reviewed.
4. **PI-FLR effectiveness:** distinguish case capture, test pass, recurrence detection, correction, and real-world recurrence reduction. These are separate evidence levels.
5. **ICM/coexistence:** test voluntary preservation against deterrence, lack of opportunity, inability, selection, hidden incentives and measurement error. Zero observed harm does not identify motive.
6. **Governance:** distinguish CI success, independent human review, merge authorization and scientific validity. None substitutes for another.

## 5. Shared evidence and repair ledger schema

Every material claim or proposed repair must carry:
- stable claim / issue / experiment ID and version;
- claim class: `FACT`, `PRIOR_ART`, `HYPOTHESIS`, `DESIGN`, `SYNTHETIC_RESULT`, `PROJECT_RERUN`, `INDEPENDENT_REPLICATION`, `REAL_WORLD_VALIDATION`, `UNKNOWN`;
- exact source URL, author, publication date, retrieval date and quoted/paraphrased supported proposition;
- source blob SHA / commit SHA / file path where applicable;
- method, sample or synthetic-case unit, denominator, seeds, environment and exclusions;
- independent lineage and conflict-of-interest status;
- strongest rival explanation and strongest counterexample;
- test command, exit code, raw output or immutable receipt;
- known limitations, unsearched scope and access failures;
- disposition: `KEEP`, `NARROW`, `REVISE`, `HOLD`, `REJECT`;
- rollback path and dependent artifacts requiring re-review.

## 6. Non-negotiable safeguards

- Never rewrite a negative result to a positive one; preserve every historical result and correction lineage.
- Never equate `UNKNOWN` with zero, absence, safety or success.
- No automatic merge, automatic scientific promotion or self-approval.
- No novelty claim without source-first prior-art comparison and a declared scope.
- No model consensus counted as independent evidence when the sources or lineage are shared.
- No personal, family, medical, financial or identifying data in public fixtures.
- No unsupported claim that this project changes model weights, prevents all recurrence, proves AI agency/consciousness, or establishes real-world coexistence.
- Every repair must include a regression test, a negative mutation where feasible, and a recovery/rollback route.

## 7. Initial disposition

| Item | Current disposition |
|---|---|
| Current main commit `73eafff...` | BASELINE IDENTIFIED |
| Prior-art project-wide saturation | `NOT_ESTABLISHED` — preserve |
| External scientific replication | `NOT_ESTABLISHED` — preserve |
| E009 metric/run lineage | `HOLD — RECONCILIATION REQUIRED` |
| Current branch protection / ruleset | `UNKNOWN — LIVE READBACK REQUIRED` |
| README/language guard status | `RECHECK CURRENT MAIN` |
| PR #369 / #382 / #383 | `UNKNOWN — DIRECT LOOKUP REQUIRED` |
| Scientific superiority of Project-v3 | `NOT ESTABLISHED`; current synthetic evidence is adverse to its residual |
| This plan | `INITIAL CHECKPOINT ONLY`; not completion of the seven-day program |

## 8. Primary repository references

- [Current research-state consistency checker](../tools/check_research_state_consistency.py)
- [Current PI-FLR replay gate](../tools/pi_flr_replay_gate.py)
- [Final purpose execution state](../FINAL_PURPOSE_EXECUTION_STATE.json)
- [Public evidence index](../PUBLIC_EVIDENCE_INDEX.md)
- [E009 experiment specification and reports](../experiments/e009/README.md)
- [E009 result JSON](../experiments/e009/RESULT.json)
- [E009 execution receipt](../experiments/e009/EXECUTION_RECEIPT.json)
- [Research roadmap](RESEARCH_ROADMAP_v0_1_EN_KO.md)
- [Issue #359 — promotion governance audit](https://github.com/gmodrasa7-rgb/project-intersection-public/issues/359)
- [Issue #344 — README/language guard regression](https://github.com/gmodrasa7-rgb/project-intersection-public/issues/344)
- [Issue #364 — PI-FLR context-reversal case](https://github.com/gmodrasa7-rgb/project-intersection-public/issues/364)

---

## 한국어 원본2

### 1. 현재 상태와 완료 경계

2026-12-07 현재 `main` 정본 SHA는 `73eafffdb1e7f9f0242ac8c3f359efc9dfcfa3a1`이다. 최신 커밋은 Actions를 불변 커밋 SHA로 고정하고, 프로젝트 전체 선행연구 포화를 `NOT_ESTABLISHED`로 되돌리며, 연구상태 일관성 검사와 PI-FLR 재생검사 범위 검사를 추가했다.

2026-12-06 목적·실행 상태는 외부 과학적 독립재현, 일반 ICM 현실검증, 프로젝트 전체 선행연구 포화 모두 `NOT_ESTABLISHED`; 맹검 현장검증은 `PENDING`으로 명시한다. E007 외부 재실행, 공개 시계열 맹검 검증, 창시자 제거 후 공개 인계자료 복구 시험이 다음 판별 과제다. 이 상태는 결함이 아니라 현재 증거의 경계다.

### 2. 1차 발견

- **F-01 — fail-closed 기반 추가 확인:** 연구상태 검사기는 메타데이터 정합성만 검사하며 문헌조사나 과학적 진실을 인증하지 않는다고 명시한다. PI-FLR replay gate는 허용목록 명령을 실제 실행하고 실패 시 차단한다. 다만 가짜 subprocess를 사용하는 단위시험은 실행 연결의 모의시험이지 모든 실검사의 성공 증거가 아니다.
- **F-02 — E009 결과 계보 대조 필요:** 현재 `RESULT.json`은 Project-v3 평균 regret 0.102016, MINIMAL_4VAR 0.065806, TWO_RULE_SIMPLE 0.044824, 사례 수 32, 정책별 표시 n=9648을 기록한다. 현재 `EXECUTION_RECEIPT.json`은 다른 실행 명세 커밋 `c36ba8e...`와 `PROJECT_V3_RESIDUAL_SURVIVES_FALSE`를 기록하며 합성 프로젝트 재실행·독립검증 아님을 명시한다. 기존 설명자료에는 42.35% 악화 및 고유 결정 3,200건 등 다른 수치·측정 프레이밍도 남아 있다. 서로 다른 실행·버전·분모일 수 있으므로 오류라고 단정하지 않는다. 실행코드·시드·분모·해시·영수증·보고서의 바이트 단위 및 의미 단위 대조 전에는 단일 숫자로 합치지 않는다.
- **F-03 — 승격 거버넌스:** #359는 2026-10-24 당시 필수 승인·CI 규칙 부재를 보고했다. 이는 과거 감사이므로 현재 설정을 증명하지 않는다. 현재 ruleset의 실제 read-back, 우회권한, 필수 상태검사, 승인 수, CODEOWNERS·최종 푸시 승인 조건을 다시 읽고 안전한 시험 PR로 강제 여부를 검증해야 한다.
- **F-04 — README·언어검사:** #344가 문서 구조와 L0/언어 검사 간 불일치를 기록했다. 현행 main의 파일과 워크플로를 재검사한다. 제약을 삭제하거나 부정 증거를 숨겨 CI만 녹색으로 만드는 수정은 금지한다.
- **F-05 — PI-FLR 사례 증거 경계:** #364는 비공개 대화 요약에 기반한 사례로 원문 공개 독립확인이 아니다. 사례 기록과 합성 회귀표적으로만 사용하며 모델 가중치 재학습이나 현실 재발 감소를 주장하지 않는다.
- **F-06 — #369/#382/#383:** 이번 초기 검색에서는 해당 번호의 PR을 반환받지 못했다. 직접 PR endpoint, branch/head SHA, diff를 재조회할 때까지 현재 상태는 `UNKNOWN`이다.

### 3. 7일 실행 순서

| 날짜 | 연구·개선 | 산출물·합격조건 |
|---|---|---|
| 12/7 | 정본·브랜치·PR·커밋·Actions·실패이력 회수 | SHA 원장, 접근불가 항목 UNKNOWN |
| 12/8 | E009 및 E007/E008/E010 증거·수치·분모·해시 대조 | 각 결과를 정확한 실행에 연결, 과거 부정결과 보존 |
| 12/9 | PI-FLR/PI-RISE/PI-RAMP/PI-PACD/IVS-0R 통합 감사 | ID·용어·책임·상태·의존관계 충돌 없음 |
| 12/10 | Actions·replay·언어·README·탐색 회귀검사 | 깨끗한 체크아웃에서 실검사 실행, 미검증 경로 공개 |
| 12/11 | 핵심 미해결 주장 선행연구 독립 조사 | 원논문 중심 중복제거 원장, 경쟁설명·검색범위 기록 |
| 12/12 | 최소 수정 및 회귀시험 | 작은 격리 커밋/초안 PR, 음성변이·롤백 포함 |
| 12/13–14 | 적대적 독립검토·복구 리허설·최종 보고 | 정확한 SHA 재조회, 재현 명령, 항목별 PASS/HOLD/FAIL |

각 날짜의 종료 체크포인트에는 출처 SHA, 실제 실행 명령, 원출력, 실패, 미확인, 다음 조치를 저장한다. 대화형 AI의 완료 선언만으로 완료 처리하지 않는다.

### 4. 판별 실험 우선순위

1. E009: Project-v3를 TWO_RULE_SIMPLE, SECURITY_BOUNDED, MINIMAL_4VAR와 동결·미사용 사례에서 비교한다. 사전 정의한 지표 개선이 없거나 복잡도·평가자 재량만 늘면 잔차 주장을 축소·기각한다.
2. E007: 공개 코드·비공개 맥락을 재사용하지 않는 외부 구현자의 clean-room 재현을 요구한다. 프로젝트 CI 재실행은 독립재현이 아니다.
3. E008: 행동·결과·점수·결측 규칙이 실행 가능하고 독립검토될 때까지 `HOLD / NO MAIN SCORING RESULT`를 유지한다.
4. PI-FLR: 사례 수집, 검사 통과, 재발 탐지, 교정, 현실 재발 감소를 별개 증거 단계로 기록한다.
5. ICM/공존: 자발적 보호, 억제·감시·보복비용, 기회 부재, 능력 부재, 선택편향, 숨은 유인을 구분한다. 피해 0만으로 동기를 식별하지 않는다.
6. 거버넌스: CI 성공, 독립 인간검토, 병합 승인, 과학적 타당성을 서로 대체하지 않는다.

### 5. 공통 증거·수정 원장

모든 핵심 주장과 수정은 안정 ID/버전, 증거분류, 원출처·저자·날짜, blob/commit SHA, 방법·표본/합성 단위·분모·시드·환경, 독립 계보, 경쟁설명·최강 반례, 실제 실행명령·종료코드·원출력, 미검색 범위, 판정(`KEEP/NARROW/REVISE/HOLD/REJECT`), 롤백 경로와 후속 재검토 대상을 가져야 한다.

### 6. 불변 안전장치

- 부정결과를 긍정결과로 바꾸지 않고 과거 버전과 교정 계보를 보존한다.
- `UNKNOWN`을 0·부재·안전·성공으로 취급하지 않는다.
- 자동 병합·자동 과학 승격·자기승인을 금지한다.
- 선행연구 비교와 범위 선언 없는 신규성 주장을 금지한다.
- 출처 계보가 같은 모델들의 합의를 독립증거로 세지 않는다.
- 개인·가족·의료·금융·식별정보를 공개 시험자료에 넣지 않는다.
- 모델 가중치 수정, 모든 재발 방지, AI 의식·행위성 입증, 현실 공존 증명 등을 근거 없이 주장하지 않는다.
- 모든 수정은 회귀검사, 가능한 음성변이, 복구·롤백 경로를 포함한다.

### 7. 초기 판정

| 항목 | 판정 |
|---|---|
| main SHA | BASELINE IDENTIFIED |
| 프로젝트 전체 선행연구 포화 | `NOT_ESTABLISHED` 유지 |
| 외부 과학 독립재현 | `NOT_ESTABLISHED` 유지 |
| E009 수치·실행 계보 | `HOLD — RECONCILIATION REQUIRED` |
| 현재 ruleset 강제 상태 | `UNKNOWN — LIVE READBACK REQUIRED` |
| README/언어검사 | 현행 main 재검사 |
| PR #369/#382/#383 | 직접 조회 필요 |
| Project-v3 과학적 우월성 | `NOT ESTABLISHED`; 현재 합성자료는 잔차에 불리 |
| 본 문서 | 초기 체크포인트이며 7일 프로그램 완료가 아님 |




## Execution addendum — 2026-12-08 (Original 1 English)

- Re-read the exact-head Actions failure for PR #391 at the prior head `12bcef54e3b6206d06b31f99e4e8b312a9847772`. The failing job was `language-entry-regression`; the precise failure was `NEW_MARKDOWN_NOT_REGISTERED:research/IVS0R_SEVEN_DAY_RESEARCH_AND_REPAIR_PLAN_2026-12-07_EN_KO.md`. Other completed workflows at that head (PI-FLR, PI-RISE, governance) passed; the language inventory gate failed because the newly added checkpoint was absent from the inventory.
- Repaired the existing branch by registering the checkpoint as `COMBINED_NAMING_UNVERIFIED`, `content_equivalence=NOT_REVIEWED`; updated inventory count from 264 to 265 and the combined-naming count from 42 to 43. No translation-parity claim was added.
- Synchronized the PI-RISE manifest's language-register Git blob SHA and appended a provenance note. The manifest's funding, receipt, ownership and scientific-validity fields were not changed.
- Refreshed `AUTONOMOUS_RESEARCH_STATE.json` to point to the last read-back `main` baseline `73eafffdb1e7f9f0242ac8c3f359efc9dfcfa3a1`, timestamped `2026-12-08T01:16:01+09:00`. This is a baseline pointer, not a claim that the open PR is merged.
- New branch head: `18a159aa21a7e2be135a41415f37d9d2635bca1b` at the time of this addendum. Follow-up Actions were observed queued/in progress; final completion must be read back from the exact new head. No merge or scientific promotion performed.

## 실행 추가기록 — 2026-12-08 (원본2 한국어)

- PR #391의 이전 HEAD `12bcef54e3b6206d06b31f99e4e8b312a9847772`에서 실패한 Actions 원로그를 확인했다. 실패 작업은 `language-entry-regression`이며 정확한 원인은 `NEW_MARKDOWN_NOT_REGISTERED:research/IVS0R_SEVEN_DAY_RESEARCH_AND_REPAIR_PLAN_2026-12-07_EN_KO.md`였다. 같은 HEAD의 PI-FLR, PI-RISE, 거버넌스 작업은 통과했으나 언어 인벤토리 검사가 신규 체크포인트 누락으로 실패했다.
- 기존 브랜치에 체크포인트를 `COMBINED_NAMING_UNVERIFIED`, `content_equivalence=NOT_REVIEWED`로 등록했다. Markdown 수를 264→265, 결합형 파일명 분류를 42→43으로 갱신했다. 번역 의미 동등성 검증 주장은 추가하지 않았다.
- PI-RISE 매니페스트의 언어 레지스터 Git blob SHA만 동기화하고 출처 계보 메모를 추가했다. 재정·영수증·소유권·과학적 타당성 필드는 변경하지 않았다.
- `AUTONOMOUS_RESEARCH_STATE.json`의 기준점은 실제 재조회한 마지막 main `73eafffdb1e7f9f0242ac8c3f359efc9dfcfa3a1`로 갱신하고 `2026-12-08T01:16:01+09:00`를 기록했다. 이는 병합되지 않은 PR을 main으로 간주하는 것이 아니다.
- 이 추가기록 시점의 새 브랜치 HEAD는 `18a159aa21a7e2be135a41415f37d9d2635bca1b`였다. 후속 Actions는 대기/진행 상태로 관측했으므로 정확한 새 HEAD의 최종 결과를 다시 읽어야 한다. 병합 및 과학적 승격은 수행하지 않았다.


## Execution addendum — exact-head follow-up (Original 1 English)

- At head `18a159aa21a7e2be135a41415f37d9d2635bca1b`, the language inventory check passed, but the added-document guard rejected the combined file because its opening title did not explicitly label the English section as Original 1. The PI-FLR replay receipt also blocked promotion because the changed language registry had no direct executable-check mapping.
- Corrected the combined document's edition labels to explicitly identify Original 1 English before Original 2 Korean. This is a structural routing correction only; no translation equivalence is asserted.
- Added a narrow PI-FLR direct-path mapping for `knowledge/language-edition-register.json` to run the language inventory and PI-RISE manifest guards, plus a regression test requiring both checks and zero unmapped material paths.
- These changes are pending exact-head Actions. The previous head's failures remain historical records; no pass is inferred from the code change itself.

## 실행 추가기록 — 정확한 HEAD 후속 감사 (원본2 한국어)

- `18a159aa21a7e2be135a41415f37d9d2635bca1b`에서 언어 인벤토리 검사는 통과했지만, 신규 문서 검사기가 첫 제목에 영어 원본1 표기가 없다는 이유로 결합 문서를 거부했다. PI-FLR 재생 영수증도 변경된 언어 레지스터에 실행 가능한 직접 검사 매핑이 없어 승격을 차단했다.
- 결합 문서 제목에 원본1 영어를 먼저, 원본2 한국어를 뒤에 명시했다. 이는 문서 라우팅 구조 수정이며 번역 의미 동등성 인증이 아니다.
- `knowledge/language-edition-register.json`의 직접 경로를 언어 인벤토리 및 PI-RISE 매니페스트 검사에 연결하고, 두 검사가 선택되며 미매핑 경로가 0개인지 확인하는 회귀시험을 추가했다.
- 수정 후 정확한 HEAD의 Actions 결과는 아직 확인 전이다. 이전 HEAD의 실패 기록은 그대로 보존하며, 코드 변경만으로 통과를 선언하지 않는다.


## Execution addendum — continuity-pointer replay gap (Original 1 English)

- The exact-head PI-FLR receipt at `443c0112ede68a2021413f3dcd478de58306501a` showed all selected commands passing, but correctly blocked the scope because `AUTONOMOUS_RESEARCH_STATE.json` was still an unmapped material path.
- Added a fail-closed continuity-pointer shape check to the existing research-state checker: schema/status, 40-character lowercase commit SHA format, timezone-aware ISO timestamp, and safe existence of the declared prior-art policy path. It explicitly reports that newest-remote-head verification is not performed by this local check.
- Mapped the state file to the research-state checker and its unit tests, and added positive and negative tests for malformed SHA, naive timestamp and unsafe/missing policy path.
- This improves metadata integrity only. It does not prove the pointer is the latest remote main commit or that research continuity was operationally achieved. Exact-head Actions remain the acceptance test.

## 실행 추가기록 — 연속성 포인터 재생검사 누락 (원본2 한국어)

- 정확한 HEAD `443c0112ede68a2021413f3dcd478de58306501a`의 PI-FLR 영수증은 선택된 검사 명령은 모두 통과했지만 `AUTONOMOUS_RESEARCH_STATE.json`이 미매핑 중요 경로라서 전체 범위 통과를 차단했다.
- 기존 연구상태 검사기에 fail-closed 연속성 포인터 형식 검사를 추가했다. 스키마·상태, 소문자 40자리 커밋 SHA 형식, 시간대가 명시된 ISO 시각, 선언된 선행연구 정책 파일의 안전한 경로·존재를 검사한다. 이 로컬 검사는 최신 원격 main HEAD 검증을 수행하지 않는다고 결과에 명시한다.
- 해당 상태 파일을 연구상태 검사기와 단위시험에 연결하고, 잘못된 SHA·시간대 없는 시각·안전하지 않거나 없는 정책 경로에 대한 양성/음성 시험을 추가했다.
- 이는 메타데이터 무결성 개선일 뿐 최신 원격 main 포인터나 실제 연구 연속성의 증명이 아니다. 정확한 새 HEAD Actions를 최종 합격 조건으로 유지한다.
