# 사전등록: 위협 기록 덮어쓰기 계측 (2026-12-21, 실행 전)

## 배경·질문
PR #412 댓글 7902987653(Independent Source Review Addendum, 2026-12-21
05:49:45Z)이 지적한 코드 결함 1·5: `threats[a] = target`은 공격자별
피해자를 하나만 보존하고, 보복 시 `threats.pop(target, None)`이 기록
전체를 지운다. 정적 사실 여부는 원본 대조로 확인한다. 남은 질문은
**이 정보 손실이 실제 실행에서 얼마나 자주 발생하는가**이다.

## 설계 (기술적 계측, 가설 검정 아님)
- 원본: `coexist_scarcity_v1.py` sha256
  `42484c0f7dd66bb8f346a1cb106c3971c49d2e56e7f7a51bd34c5dcec9a733dc`
  (PR #412 head 86fefb6에서 다시 받아 해시 재계산, 로컬과 일치).
- 계측본 `coexist_threat_overwrite_audit.py`: 원본 복사 후 카운터와
  그림자 장부(shadow: 공격자→피해자 집합, 동역학에 미사용)만 추가.
  행동·보상·난수 소비는 변경하지 않는다.
- 조건: 원본 420회와 동일 — 변형 7종 × regen_scale 0.1/0.05 ×
  시드 0–29, 2000턴, 협정2/자유30.
- 동역학 동일성 검사: 기준선·전부제거 × scale 2종 × 시드 0–4(20회)에서
  계측본의 원본 키 전체가 원본 실행과 정확히 일치해야 한다.
  불일치 시 결과 무효로 기록하고 중단한다.
- 결정성: PYTHONHASHSEED 1 vs 42, 기준선 시드 0–2 출력 일치 확인.

## 측정 지표 (실행당, 조건별 평균과 합계)
- take_on_pact: 협정원 대상 TAKE 성공(threats 기록 발생) 횟수
- threat_new / overwrite_same / overwrite_diff: 기록이 신규/같은 피해자
  덮어쓰기/다른 피해자 덮어쓰기인 횟수. overwrite_diff가 정보 손실 사건.
- overwritten_pairs: 덮어써진 (공격자,피해자) 고유 쌍 수
- retaliate_exec / retaliate_loot_zero: 보복 실행과 loot=0인데 pop되는 횟수
- shadow_victims_at_pop / shadow_uncompensated_at_pop: 보복 pop 시점에
  그림자 장부에 있던 피해자 수와, 보상받은 1명을 제외한 미보상 피해자 수
  (그림자 장부는 pop 시 함께 비움 — 실제 자료구조의 소거를 모사)
- upgrade_exec / upgrade_buffer_mean: UPGRADE 실행 횟수와 실행 직전
  `resource - 14*level`(>=6 보장)의 평균. 결함 2의 버퍼 크기 기술.
- max_threat_entries: 동시 threats 항목 수 최대값

## 판정 기준 (사전 고정)
- overwrite_diff / take_on_pact 비율과 shadow_uncompensated 합계를
  조건별로 보고한다. 비율이 0에 가까우면 "결함은 있으나 이 설정에서는
  드묾", 크면 "보복·보상 수치 해석에 정보 손실이 실질적으로 섞임"으로
  기록한다. 어느 쪽이든 기존 생존 수치 자체의 재현성은 별개 문제로 분리.
- 수정본(다중 피해자 보존) 실행은 이번 범위 밖(NOT_RUN). 수정 방식
  (보상 분배 규칙)이 새 설계 선택이라 별도 사전등록이 필요하다.

## 한계
- 계측은 이 모형·설정 안의 빈도일 뿐, 결함의 일반적 중요도를 말하지 않는다.
- 그림자 장부는 "잃어버린 연결 수"의 상한 모사이며, 수정본 동역학이 아니다.
