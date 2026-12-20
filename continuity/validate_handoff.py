#!/usr/bin/env python3
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
POLICY=ROOT/"continuity"/"handoff-policy.json"
SCHEMA=ROOT/"continuity"/"handoff-receipt-schema-v1.json"
BRIDGE=ROOT/"continuity"/"execution-evidence-bridge-v1.json"
errors=[]

def req(v,m):
    if not v: errors.append(m)

p=json.loads(POLICY.read_text(encoding="utf-8"))
s=json.loads(SCHEMA.read_text(encoding="utf-8"))
b=json.loads(BRIDGE.read_text(encoding="utf-8"))

req(p.get("schema_version")=="1.0","handoff policy schema drifted")
req(p.get("role")=="transaction_provenance_not_third_canonical","handoff layer was promoted into a third canonical store")
g=p.get("guards",{})
for k in ["public_push_is_success","github_change_is_local_truth","local_access_is_publication_authority","staging_is_canonical","receipts_are_scientific_validation"]:
    req(g.get(k) is False,f"guard must remain false: {k}")
req(g.get("previous_canonical_unchanged_on_failure") is True,"failure may mutate previous canonical")
req(g.get("source_authority_over_distillation") is True,"source authority over distillation lost")
req("QUARANTINED" in p.get("states",[]),"quarantine state missing")
req("ROLLBACK_REQUIRED" in p.get("states",[]),"rollback state missing")

required=set(s.get("required",[]))
for field in p.get("required_receipt_fields",[]):
    req(field in required,f"policy-required receipt field absent from JSON schema: {field}")

protocol=(ROOT/"continuity"/"GITHUB_LOCAL_HANDOFF_PROTOCOL.md").read_text(encoding="utf-8")
for phrase in [
    "PUBLIC_PUSH != SUCCESS",
    "LOCAL_ACCESS != PUBLICATION_AUTHORITY",
    "transaction / provenance layer",
    "QUARANTINED / UNRESOLVED",
]:
    req(phrase in protocol,f"protocol lost required boundary: {phrase}")

req(b.get("schema_version")=="1.0","execution bridge schema drifted")
req(b.get("role")=="cross-system-state-mapping_only_not_a_third_canonical_store","execution bridge was promoted into a third canonical store")
mapping=b.get("execution_to_handoff_state",{})
for state in ["PROPOSED","INVESTIGATED","DESIGNED","IMPLEMENTED","TESTED","VERIFIED","COMMITTED","PERSISTED"]:
    req(state in mapping,f"execution state mapping missing: {state}")
guards=b.get("guards",{})
for key in ["external_persisted_equals_pi_local_commit","execution_receipt_is_scientific_validation","execution_status_promotes_research_claim","private_execution_receipts_public_by_default","unknown_or_missing_evidence_is_pass","pi_research_claims_changed_by_workflow_state"]:
    req(guards.get(key) is False,f"execution bridge guard must remain false: {key}")
for key in ["previous_canonical_unchanged_on_failure","conflicts_quarantined_not_overwritten","public_readback_required_before_public_success","local_readback_required_before_local_commit"]:
    req(guards.get(key) is True,f"execution bridge guard must remain true: {key}")
verification=b.get("verification_requirements",{})
for key in ["independent_verifier_id_differs_from_implementer_id","criterion_level_pass_evidence_required","fresh_target_readback_required","expected_and_observed_sha256_must_match"]:
    req(verification.get(key) is True,f"verification requirement missing: {key}")
req(verification.get("local_structural_audit_without_external_authentication_verdict")=="INDETERMINATE","local structural audit must not self-certify PASS")
req(b.get("additional_pi_completion_requirement")=="COMMITTED_TO_LOCAL_STATE","PI local commit completion gate missing")

if errors:
    print("HANDOFF PROTOCOL AUDIT FAILED")
    for e in errors: print("-",e)
    sys.exit(1)
print("Handoff protocol audit passed.")
