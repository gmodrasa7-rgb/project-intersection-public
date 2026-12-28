# ICM-0 v0.5 — Independent Review Record

- Date: 2026-12-28
- Artifact under review: ICM-0 v0.5 normative specification and Python implementation
- Evidence status: boundary hypothesis and formal model; not empirical proof
- Synthetic data: reported as not used
- Verification gate: IVS-0R
- Source package persistence: NOT_INCLUDED_IN_THIS_COMMIT; the exact v0.5 source text and complete Python/test files were not available in the execution payload used for this commit. This record must not be mistaken for the source package.
- Test status: 28 local tests are reported by the artifact metadata; independent execution receipt was not available here. GitHub CI: NOT_RUN.

## 1. Scope and claimed design

The reviewed v0.5 design separates non-derogable individual continuance rights from physical resource fulfillment and Tier-2 incentives. It defines provisional claims and escrow reservations, six challenge statuses, an open-world absence rule, exit continuity, a five-part dispute review, integer serialization, Ed25519 signatures, and signed read-back receipt metadata.

The provisional escrow formula is:

`R_ICM = max(0, R_total - sum(IndCM_i) - sum(ProvisionalIndCM_j))`

The stated status set is `NOT_CHALLENGED`, `CHALLENGE_PENDING`, `CHALLENGE_UPHELD`, `CHALLENGE_REJECTED`, `VERIFICATION_EXPIRED`, and `VERIFIED`.

## 2. Review findings

### P0 — must be corrected before acceptance

1. **Expiry state can release escrow before the deadline.** A caller-supplied `VERIFICATION_EXPIRED` status can release a reservation without checking `current_epoch > escrow_deadline_epoch`.
2. **Pending challenge can expire without adjudication.** The current deadline branch releases any non-verified claim after the deadline, including `CHALLENGE_PENDING`, conflicting with the rule that a pending challenge remains reserved until adjudication.
3. **Challenge status is caller-controlled rather than an enforced state machine.** A caller can set `CHALLENGE_UPHELD` and release escrow without a signed, authorized, claim-bound adjudication receipt and validated transition.
4. **External read-back is not performed by the described receipt checks.** Digest consistency and a retriever's Ed25519 signature authenticate a signed assertion about a URI/digest; they do not prove that bytes were independently fetched from that external URI. The verifier must retrieve bytes through an independent path and hash the retrieved bytes itself.
5. **Aggregate Sybil cap is optional.** If active provisional claims exist, omission of `max_total_escrow_units` must fail closed if the specification requires a mandatory aggregate cap.

### P1 — required design clarification or hardening

- Connect `eligibility_basis`, per-claim caps, and `calculation_basis` to an authenticated policy/evidence registry; string presence or equality of two cap integers does not prove the underlying calculation.
- Replace delimiter-based canonical serialization with an unambiguous, versioned encoding (for example, length-prefixed fields or canonical CBOR/JSON with strict schema).
- Define verifier registry versioning, key rotation/revocation semantics, and historical validity.
- Define independence constraints among author, retriever, verifier, adjudicator, and policy authority.
- Clarify duplicate-source-hash policy and legitimate multi-entity evidence reuse.
- Specify the treatment of integer-division residual resources in scarcity allocation.

## 3. Required regression cases

Proposed additional tests:
- T29: reject pre-deadline `VERIFICATION_EXPIRED`.
- T30: preserve `CHALLENGE_PENDING` escrow after deadline until adjudication.
- T31: reject unsigned `CHALLENGE_UPHELD`.
- T32: reject active provisional claims when aggregate cap is absent.
- T33: reject mismatch against bytes independently retrieved from the external URI.
- T34: enforce declared verifier/retriever independence policy.
- T35: reject cap values not derived from the registered calculation basis.
- T36: prove canonical encoding distinguishes delimiter-containing fields.
- T37: reject replayed adjudication receipts.
- T38: reject unauthorized or unrecorded escrow-cap policy changes.

## 4. Evidence and disposition

| Item | Status |
|---|---|
| EN/KO v0.5 normative clauses and formula consistency | PASS, based on reviewed supplied text |
| Integer arithmetic design | PASS, based on reviewed supplied code description |
| Ed25519 cryptographic verification implementation | PASS, based on reviewed supplied code description |
| External storage byte retrieval | FAIL |
| Enforced challenge state transitions | FAIL |
| Deadline and pending-challenge semantics | FAIL |
| Mandatory aggregate escrow cap | FAIL |
| Calculation-basis validation | FAIL / incomplete |
| 28 local tests independently rerun in this persistence operation | NOT_RUN |
| Exact-head GitHub CI | NOT_RUN |
| Source package files copied by this commit | NOT_INCLUDED |

**Disposition: REVISION_REQUIRED.** Do not mark v0.5 accepted or merge implementation changes until P0 findings are fixed and regression evidence is attached. Preserve this review record and the earlier failure history; do not rewrite reported local test results as independently verified results.

## 5. Attribution and source boundaries

The source artifact identifies Project Intersection as the research project and records the human research originator and AI-assisted structuring/math verification. This review record does not alter that attribution. It is a review derivative, not a replacement for the normative source, the Python implementation, or the failure regression index.
