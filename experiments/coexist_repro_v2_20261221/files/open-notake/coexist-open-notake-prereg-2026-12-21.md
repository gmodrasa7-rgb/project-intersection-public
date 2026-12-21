# COEXIST 개방형 구호 × TAKE 금지·무작위 정책 사전등록 (2026-12-21, 실행 전 기록)

## 입력·전제
- 이번 실행 시작 시 PR #412 댓글 3건(Claude 7898251119, 16/16 공유 7898743627,
  탈퇴메커니즘+개방형 공유 7900850762), 이슈 #413 댓글 0건. 새 외부 답글 없음.
  PR #412는 open/Draft, head 86fefb6, base main b873260, mergeable_state clean(CI 통과 아님).
- 직전 실험(coexist-open-rescue-2026-12-21.md): 개방형 구호는 자유 코호트 생존을
  크게 높였으나 TAKE 11440회(0.1)로 최대급이라 "약탈+강제 재분배 순환" 경쟁가설이
  강하게 남았고, 무작위 정책 대조는 NOT_RUN이었다. 이번 실험은 그 두 가지를 분리한다.

## 질문·가설
- H-OPEN-NOTAKE: TAKE를 전원에게 금지해도 개방형 구호의 자유 코호트 이득이
  폐쇄형 구호 대비 유지되는가? 유지되면 약탈 순환만으로 설명되지 않는다.
- 경쟁가설 H-PLUNDER: TAKE 금지 시 개방형 이득이 사라지거나 전체 생존이 크게
  하락한다(직전 효과는 약탈+강제 재분배 순환이었다).
- 경쟁가설 H-RANDOM: 무작위 행동(eps=1.0)에서도 개방형 구호 생존이 학습
  조건과 비슷하면, 효과는 학습·자발 선택이 아니라 자동 구호 규칙 자체에서 온다.
  자동 구호·자동 보복·강제 REST는 무작위 조건에서도 유지되므로 순수 무작위가 아니다.

## 설계 (실행 전 고정)
- 32개체(협정16/자유16), 2000턴, gamma=0.99, lr=0.2, regen_scale 0.1/0.05,
  새 시드 4000–4029, JOIN 전부 금지, LEAVE 전부 허용,
  그 외 제도(자동보복·채무·강제REST) 전부 켬. 총 5조건×2scale×30시드=300회.
- 조건 5종:
  1. open: eps=0.08, 구호 개방(전원), TAKE 허용(자유 소속만, 기존 규칙) — 새 시드 재현 대조
  2. open_no_take: eps=0.08, 구호 개방, TAKE 전원 금지(no_take_ever 전원)
  3. closed_no_take: eps=0.08, 구호 폐쇄(최초 협정 코호트 내부만), TAKE 전원 금지
  4. open_random: eps=1.0, 구호 개방, TAKE 허용 — 자동 메커니즘은 유지
  5. open_no_take_random: eps=1.0, 구호 개방, TAKE 전원 금지 — 자동 메커니즘은 유지
- 쌍차이 95% CI는 표본 SD + t(df=29, 2.045), 다중비교 보정 없음(탐색적).
- 사전 지정 비교: open_no_take−closed_no_take(전체·자유코호트·협정코호트),
  open_no_take−open, open_random−open, open_no_take_random−open_no_take.
- 검산 assert: 코호트 합=전체, 소속 분해 합=생존, 생존+사망=16.
  TAKE 금지 조건은 take 이벤트 0이어야 한다(assert).
- 결정성 검사: PYTHONHASHSEED 1 vs 42, 시드 4000–4002, open_no_take 조건 출력 일치.
- 판정 기준: H-OPEN-NOTAKE 지지는 두 scale 모두 open_no_take−closed_no_take
  자유코호트 CI가 0을 초과하고 전체 생존 CI 하한이 −1.0보다 클 때만 "지지 방향".
  그 외는 MODIFY/HOLD/기각 방향으로 음성 결과 보존.
  탈퇴권 가치 자체는 생존 지표로 판정 불가(UNKNOWN 유지).
  자동 강제 기부이므로 자발 협력으로 해석 금지.
- NOT_RUN으로 남는 것: 기부 강제 제거(자발 GIVE만), 구호 임계값 민감도,
  중간 비율(8/24) 스윕.
