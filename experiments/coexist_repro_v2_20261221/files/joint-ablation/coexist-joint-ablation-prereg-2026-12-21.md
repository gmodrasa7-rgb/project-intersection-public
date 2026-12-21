# COEXIST JOINT 제거 × 정책 사전등록 (2026-12-21, 실행 전)

## 질문
개방형 구호+TAKE 금지+자발 GIVE 제거(novol) 설정에서 무작위 정책의
생존 우위(random_novol−learn_novol, 시드 5000–5029에서 +4.43/+1.63)가
JOINT 조정 성립 빈도 차이(random 3410쌍 대 learn 2139쌍, scale 0.1)에서
오는가?

## 설계 (단일 변수: JOINT 행동 가용성 × 정책)
- 기준 코드: `coexist_voluntary_give.py`에 `no_joint` 플래그만 추가한
  사본 `coexist_joint_ablation.py`. no_joint 시 행동 집합에서 JOINT 제외,
  탐욕 후보에서도 제외(자동 행동의 Q 오염 방지, novol과 동일 방식).
- 공통: 32개체(협정16/자유16), 2000턴, gamma=0.99, lr=0.2,
  regen_scale 0.1/0.05, JOIN 금지, LEAVE 허용, 전원 자동 구호(open),
  TAKE 전면 금지, 자발 GIVE 제거(novol), 자동보복·채무·강제REST 켬.
- 조건 4종: learn_joint(eps .08), learn_nojoint, random_joint(eps 1),
  random_nojoint.
- 새 시드 7000–7029 (조건당 30, 총 240회). 쌍차이 t 95% CI
  (표본 SD, df=29, t=2.045), 다중비교 보정 없음(탐색적).

## 사전 지정 판정
- 주 지표: 전체 생존. 보조: 최초 코호트별 생존, 행동 빈도.
- 상호작용 [(random_nojoint−learn_nojoint)−(random_joint−learn_joint)]:
  CI 상한<0이면 H-JOINT-MECH 지지(JOINT 제거가 무작위 우위를 줄임).
  0 포함이면 미확인, CI 하한>0이면 기각 방향.
- 정책별 JOINT 제거 효과(learn_nojoint−learn_joint,
  random_nojoint−random_joint)도 보고한다. JOINT 자체가 생존 자원
  (개체당 최대 4.0)이므로 제거는 양쪽 모두 해로울 수 있으며, 그 경우
  상호작용만이 메커니즘 판정 근거다.

## 선언된 교란·한계
- no_joint는 행동 집합 축소로 무작위 선택 확률 분모와 Q 구조를 함께
  바꾼다. 복합 효과이며 순수 JOINT 인과 단정 금지.
- 자동 강제 기부이므로 자발 협력으로 해석 금지. "고지능" 해석 금지
  (상태표현은 자원·에너지 3단계+소속뿐).
- 탈퇴권 가치 자체는 이 모형으로 판정 불가(UNKNOWN 유지).
- 검산 assert: 코호트 합=전체, TAKE=0, 자발 GIVE=0, nojoint 조건
  JOINT 쌍=0. 결정성 PYTHONHASHSEED 1 vs 42 대조(부분 재실행).
