# COEXIST 자발 GIVE 제거 × 정책 사전등록 (2026-12-21, 실행 전 기록)

## 입력·전제
- 직전 결과: 개방형 구호+TAKE 전면 금지에서 무작위(eps=1) 전체 생존이 학습
  (eps=0.08)보다 +5.60 [5.09,6.12] (scale 0.1), +0.77 [0.37,1.17] (0.05) 높았으나
  GIVE 횟수가 약 3배(11865 vs 4066)라 무작위 자발 GIVE가 추가 재분배로
  작동했을 교란이 남았다 (`coexist-open-notake-2026-12-21.md` 4·6절 후보 (a)).
- 실행 시작 시 PR #412 댓글 4건(최신 7901619974, 2026-12-21T04:30:46Z),
  이슈 #413 댓글 0건. 새 외부 답글 없음. PR #412 open/Draft head 86fefb6.

## 질문·가설
- H-GIVE-CONFOUND: 무작위 우위는 자발 GIVE 재분배 교란이다. 자발 GIVE를
  행동 집합에서 제거(자동 구호만 유지)하면 무작위−학습 전체 생존 격차가
  크게 줄거나 사라진다.
- H-LEARN-HARM (경쟁): 자발 GIVE 제거 후에도 무작위가 학습보다 높다.
  이 설정의 Q-learning 자체가 생존에 해롭다.
- 판정 기준(사전 지정): 주 대비는 전체 생존의 상호작용
  [(random_novol − learn_novol) − (random_vol − learn_vol)] 쌍차이 t 95% CI.
  CI 상한 < 0 이면 H-GIVE-CONFOUND 지지 방향. 부차 대비:
  random_novol − learn_novol (CI가 0 포함/하한>0 여부로 H-LEARN-HARM 판정),
  각 정책 내 novol − vol. 코호트별(협정/자유)도 같은 대비 보고.
  다중비교 보정 없음(탐색적).

## 설계 (실행 전 확정)
- 32개체(협정16/자유16), 2000턴, gamma=0.99, lr=0.2, regen_scale 0.1/0.05,
  새 시드 5000–5029, 조건당 30시드, 총 240회.
- 공통: JOIN 금지, LEAVE 허용, rescue_mode=open(전원 자동 구호),
  no_take_all=True(TAKE 전면 금지), 자동보복·채무·강제REST 켬.
  (TAKE 금지 조건을 고른 이유: 무작위 격차가 가장 컸고 약탈 교란이 없음.)
- 4조건: learn_vol(eps .08, 자발 GIVE 허용=직전 open_no_take 재현 조건),
  learn_novol(eps .08, 자발 GIVE 제거), random_vol(eps 1, 허용=직전
  open_no_take_random 재현 조건), random_novol(eps 1, 제거).
- 자발 GIVE 제거 = Agent.actions()에서 "GIVE" 제외. 자동 구호(dec 단계의
  강제 GIVE)는 유지. GIVE 횟수를 give_auto/give_voluntary로 분리 기록.
- 한계 사전 선언: 행동 집합 축소는 무작위 선택 확률(분모)과 Q 표 구조를
  함께 바꾼다. 따라서 novol 효과는 "자발 GIVE 제거 + 행동 분포 변화"의
  복합 효과이며 순수 GIVE 인과로 단정 금지. 자동 강제 기부이므로
  자발 협력 해석 금지. 탈퇴권 가치는 생존 지표로 판정 불가(UNKNOWN 유지).

## 재현·검산
- 원본 `coexist_open_notake.py` 복사 후 최소 패치(no_voluntary_give 파라미터,
  give_auto/give_voluntary 분리, __main__ 설계 교체). 그 외 규칙 동일.
- 검산 assert: 코호트 합=전체, 소속 분해 합=생존, 생존+사망=16, take=0,
  novol 조건 give_voluntary=0, give=give_auto+give_voluntary.
- 결정성: PYTHONHASHSEED 1 vs 42, 시드 5000–5002, random_novol 출력 일치 확인.
- 음성·불리한 결과 삭제 없이 보존. 병합 없음, 결과는 PR #412 댓글 공유 시도.

## 실행 중 오류·수정 기록 (사전등록 후, 유효 실행 전)
- 1차 실행은 검산 assert(give_voluntary=0)에서 중단됐다. 원인: 자동 구호
  GIVE가 Q표에 학습되어, 행동 집합에서 제거해도 탐욕 선택이 Q표의 GIVE를
  자발 선택했다(learn_novol 시드 5000에서 자발 GIVE 49회). 즉 행동 집합
  제거만으로는 자발 GIVE 제거가 되지 않는다.
- 수정: novol 조건에서 탐욕 선택 후보에서 GIVE를 명시 제외(그 외 동일).
  vol 조건 동작은 바꾸지 않았다. 1차 실행 결과는 유효 결과로 쓰지 않으며
  이 기록으로 보존한다. 수정 후 코드 해시는 결과 보고에 기록한다.
- 부수 발견(미검증): 원본에서도 자동 RETALIATE가 Q표에 학습되어 탐욕
  선택 후보에 들어갈 수 있다. 이번 실험 범위 밖, 후속 점검 후보 NOT_RUN.
