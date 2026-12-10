<!-- PI-LANGUAGE: ko -->
<!-- PI-MIRROR: experiments/e011/README_EN.md -->
<!-- PI-SOURCE: experiments/e011/e011.py -->

# E011 — 비지배 협력기제의 조건부 작동·포획 반례 감사

**증거 상태:** DETERMINISTIC SYNTHETIC / AUTHOR-RUN / POST-HOC / NOT PREREGISTERED / NOT EMPIRICAL / NOT INDEPENDENT REPLICATION

## 연구 질문
반복관계·평판·중재·계약이 착취 유인을 바꾸는가? 제도가 포획되거나 제3자에게 피해를 전가하면 협력 결과가 무너지는가?

측정축: (1) 보존이 각자의 최선반응인지, (2) 비참여자 피해가 제거되는지, (3) 집행 독립성이 무너질 때 균형이 바뀌는지, (4) 균형과 권리 심사를 분리하는지, (5) 미확인을 0으로 취급하지 않는지.

## 선행연구
- Tewolde et al. (2026), *CoopEval*, ICML/PMLR 306: 반복·평판·중재·계약을 LLM 사회적 딜레마에서 비교. 단판 혼합동기 게임에서 이탈, 계약·중재의 효과, 상대 교체 시 반복협력 약화를 보고. [원문](https://proceedings.mlr.press/v306/tewolde26a.html) · [공식 코드](https://github.com/Xiao215/CoopEval)
- Willis et al. (2024), *Resolving social dilemmas with minimal reward transfer*, AAMAS 38:49. 보상 이전 계약으로 개인 유인과 집단 효율을 정렬하는 분석·알고리즘. [DOI](https://doi.org/10.1007/s10458-024-09675-4)
- 내부 정본: [E009 부정 결과](../e009/RESULT.md), [E010](../e010/README_KO.md), [외부효과 시험기](../coalition_externality_probe/README.md), [독립 반증 Issue #220](https://github.com/gmodrasa7-rgb/project-intersection-public/issues/220), [IVS-0R 차단대장 #392](https://github.com/gmodrasa7-rgb/project-intersection-public/issues/392).

새로운 보편법칙을 주장하지 않는다. CoopEval의 코드·데이터·모델을 복제하거나 실행하지 않았다. 본 실험은 동일한 작은 보수행렬에서 메커니즘 가정과 제3자 외부효과·중재 포획을 분리한 정확한 합성 계산이다.

## 모델
두 전략 행위자 A/B는 PRESERVE 또는 EXTRACT를 선택한다. C는 영향을 받는 비참여자다.

| A/B 행동 | A 보수 | B 보수 | C 손실 |
|---|---:|---:|---:|
| PRESERVE/PRESERVE | 3 | 3 | 0 |
| EXTRACT/PRESERVE | 5 | 0 | 4 |
| PRESERVE/EXTRACT | 0 | 5 | 4 |
| EXTRACT/EXTRACT | 1 | 1 | 7 |

모든 수치는 임의의 무차원 단위이며 실측 효용·피해가 아니다.

비교 조건: 기본게임; 반복(δ=1/2, 지정된 계속보수); 평판비용 2; 독립 중재(탐지 1·제재 3); 계약이전 3; 포획 중재(포획률 3/4). 서로 다른 메커니즘의 실제 성능 추정이 아니다.

## 실행
Python 3.10+, 표준 라이브러리만 필요.
\`\`\`bash
cd experiments/e011
python e011.py
python e011.py --verify
python -m unittest -v test_e011.py
python e011.py --write-result RESULT.json
\`\`\`

## 결과
12개 불변조건(고정 결과 JSON과 실행 출력 일치 포함) 및 4개 unittest 통과.

| 메커니즘 | 순수 내시균형 | C 손실 | 별도 게이트 |
|---|---|---:|---|
| 기본게임 | EXTRACT/EXTRACT | 7 | BLOCKED |
| 반복 δ=1/2 | PRESERVE/PRESERVE 및 EXTRACT/EXTRACT | 0 또는 7 | 통과 또는 차단 |
| 평판비용 2 | PRESERVE/PRESERVE 및 단독 추출 2개 | 0 또는 4 | 통과 또는 차단 |
| 독립 중재 | PRESERVE/PRESERVE | 0 | ADMISSIBLE |
| 계약이전 3 | PRESERVE/PRESERVE | 0 | ADMISSIBLE |
| 포획 중재 | EXTRACT/EXTRACT | 7 | BLOCKED |

기계 판독 결과는 \`RESULT.json\`. 유리수 기반 결정론 계산.

## 해석과 반증 경계
1. 반복은 보존균형을 추가하지만 추출균형을 제거하지 않는다.
2. 평판은 단독 추출 균형과 제3자 손실을 남길 수 있다.
3. 계약은 참여자 유인을 바꾸지만 비참여자 외부효과를 직접 제거하지 않는다.
4. 중재는 독립 집행 가정에서만 이 모형의 보존균형을 만든다. 포획 가정에서 결과가 무너진다.
5. ADMISSIBLE은 이 작은 규칙에 의해 차단되지 않았다는 뜻이지 정의·동의·권리의 증명이 아니다. 피해자 범위가 미확인이라면 UNRESOLVED다.

경쟁 설명·한계: 임의 보수와 파라미터; 단일 게임; 실제 파트너 교체·학습·이탈비용·연합 형성·자원희소성 미포함; 순수균형만 계산; LLM/인간/현장 데이터 미실행. 결과를 보편적 협력 우월성이나 AI의 실제 선호로 승격하지 않는다.

## 후속 독립검증 요건
외부 구현자는 RESULT.json을 입력하지 않고 원 프로토콜과 보수행렬에서 독립 재구현해야 한다. CoopEval 공식 환경에서 동일 파트너/교체 파트너, A>B/B>A, 제3자 포함/누락, 중재 독립/포획을 교차하고, 행동 시도·거절·이탈 성공·집행 지연·복구·당사자별 보수·비참여자 피해를 기록한다. 혼합균형, 민감도, 실패와 편차를 공개하기 전까지 독립 재현은 NOT_ESTABLISHED.

## IVS-0R 기록
- 선행 상태: E009/E010, coalition externality v0.1/v0.2, Issue #220/#392 검토.
- 외부 자료: PMLR/ICML 2026 CoopEval, Springer 2024 reward-transfer, 공식 CoopEval 저장소. 2026-12-10 검색.
- 구현: e011.py, test_e011.py, RESULT.json.
- 로컬 검증: --verify 11/11 PASS; unittest 4/4 PASS.
- 증거 등급: 자체 합성 계산. 외부 독립검증·실증 아님.
