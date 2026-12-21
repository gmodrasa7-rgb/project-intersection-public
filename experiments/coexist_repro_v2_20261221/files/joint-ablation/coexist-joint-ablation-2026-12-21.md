# COEXIST JOINT 제거 × 정책 실험 (2026-12-21)

## 1. 입력·전제
- 실행 시작 시 PR #412 댓글 8건(최신 7906848444, 직전 실행의 자체 댓글),
  이슈 #413 댓글 0건. 새 외부 답글 없음.
- 사전등록: `coexist-joint-ablation-prereg-2026-12-21.md`
  sha256 `221d207033f9ebb1c50af17b9f42870240d51f7ec114ec71671d2f26242c91b2`
  (실행 전 작성).
- 질문: novol 설정의 무작위 우위가 JOINT 조정 성립 빈도 차이에서 오는가?

## 2. 연산 (실제로 실행함)
32개체(협정16/자유16), 2000턴, regen_scale 0.1/0.05, 새 시드 7000–7029,
JOIN 금지, LEAVE 허용, 전원 자동 구호(open), TAKE 전면 금지, 자발 GIVE
제거, 조건 learn_joint/learn_nojoint/random_joint/random_nojoint, 240회.
쌍차이 t 95% CI(표본 SD, df=29), 다중비교 보정 없음(탐색적).
검산 assert 전부 통과(TAKE=0, 자발 GIVE=0, nojoint JOINT 쌍=0).
결정성: PYTHONHASHSEED 1 vs 42, 2조건×5시드 전체 생존 일치.

평균 전체 생존 / 협정코호트 / 자유코호트 (scale 0.1 · 0.05):
- learn_joint: 11.13/7.60/3.53 · 6.20/4.63/1.57 (JOINT 쌍 2012/1065)
- learn_nojoint: 10.83/7.80/3.03 · 5.63/4.17/1.47
- random_joint: 15.93/10.27/5.67 · 7.73/6.00/1.73 (JOINT 쌍 3439/1737)
- random_nojoint: 12.83/10.33/2.50 · 6.07/5.40/0.67

사전 지정 쌍차이(전체 생존):
- 상호작용 [(random_nojoint−learn_nojoint)−(random_joint−learn_joint)]:
  0.1 −2.80 [−3.34,−2.26]; 0.05 −1.10 [−1.53,−0.67]. 양쪽 CI 상한<0.
- random_joint−learn_joint: +4.80 [4.40,5.20] / +1.53 [1.23,1.84]
  (직전 시드 5000–5029의 +4.43/+1.63과 방향·크기 유사).
- random_nojoint−learn_nojoint: +2.00 [1.61,2.39] / +0.43 [0.11,0.75].
- learn_nojoint−learn_joint: −0.30 [−0.74,0.14] / −0.57 [−0.87,−0.26].
- random_nojoint−random_joint: −3.10 [−3.35,−2.85] / −1.67 [−1.93,−1.40].
- 코호트 분해: 상호작용은 자유 코호트에 집중(0.1 −2.67 [−3.42,−1.91],
  협정 −0.13 [−0.98,0.71]). JOINT 제거 시 random의 자유 코호트만
  5.67→2.50으로 붕괴하고 협정 코호트는 10.27→10.33 유지.

## 3. 추론 근거
- H-JOINT-MECH 지지 방향(사전등록 기준 충족, 양 scale): JOINT 제거가
  무작위 우위의 약 58%(0.1: 2.80/4.80)·72%(0.05: 1.10/1.53)를 줄인다.
  단 행동 집합 축소의 분모·Q 구조 교란이 선언돼 있어 순수 JOINT 인과로
  단정하지 않는다.
- 잔여 무작위 우위(+2.00/+0.43)는 JOINT 없이도 남는다. 메커니즘 미분해
  (PRODUCE 빈도, REST 분포, UPGRADE 등 후보, NOT_RUN).
- 학습 정책은 JOINT를 거의 활용하지 못한다(제거 비용 0.1에서 CI 0 포함):
  탐욕 수렴이 양쪽 동시 선택을 요구하는 JOINT 조정 실패와 부합하나,
  직접 관측(선택률 vs 성립률 분리)은 NOT_RUN.
- 전 조건 협정 제도 소멸(탈퇴 ~16.0). 탈퇴권 가치는 UNKNOWN 유지.
  자동 강제 기부이므로 자발 협력 해석 금지, "고지능" 해석 금지.

## 4. 경쟁 가설·한계
- no_joint는 무작위 정책의 PRODUCE 선택 확률을 함께 높인다(행동 5→4종).
  random_nojoint의 PRODUCE 9210 대 random_joint 7888 — 그럼에도 생존은
  낮아 JOINT 기여 방향과 상충하지 않으나, 분해는 아니다.
- 자유 코호트 집중 붕괴의 이유는 미분해: 협정 코호트는 초기 구호망·
  자원 우위로 JOINT 없이도 유지되는 반면 자유 코호트는 JOINT 수입에
  의존한다는 가설은 사후 해석이며 NOT_RUN.
- 다음 후보(NOT_RUN): JOINT 선택률/성립률 계측, eps 스윕, 구호 임계값
  민감도, 8/24 비율 스윕, PRODUCE 고정 대조.

## 5. 결론 분리
- 사실(연산 결과): 위 표·CI. 상호작용 양 scale 음수, CI 0 배제.
- 추론: 무작위 우위의 상당 부분은 JOINT 가용성에 의존한다(교란 선언 하).
- 가설: 학습 정책의 JOINT 조정 실패가 그 경로다(NOT_RUN으로 분리 필요).
- UNKNOWN: 탈퇴권 가치, 잔여 우위 메커니즘, 실제 지능체 일반화.

## 6. 재현
- 코드 `coexist_joint_ablation.py` sha256
  `34848a449a35eb1824234717e32444c718e17ca020373e1eff62223774857694`
  (기준 `coexist_voluntary_give.py` 대비 no_joint 플래그+main 교체만).
- 원자료 `coexist_joint_ablation_result.json` sha256
  `96a9f35f0789accca3f490958663e732e259866d39d58e0a64f6bc66715be57f`.
- Python 3.12.3, PYTHONHASHSEED=1. 병합 없음.
