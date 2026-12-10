#!/usr/bin/env python3
"""E011 finite mechanism audit; Python 3.10+, standard library only.
Deterministic author-specified model; not an LLM or field evaluation.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

A=("PRESERVE","EXTRACT")
BASE={("PRESERVE","PRESERVE"):(3,3),("EXTRACT","PRESERVE"):(5,0),
      ("PRESERVE","EXTRACT"):(0,5),("EXTRACT","EXTRACT"):(1,1)}
def q(x): return x if isinstance(x,Q) else Q(str(x))
def payoff(profile, mech="BASELINE", p=None):
    p=p or {}; a,b=profile; u,v=BASE[profile]
    loss=0 if profile==("PRESERVE","PRESERVE") else (7 if a==b=="EXTRACT" else 4)
    if mech=="REPETITION":
        d=q(p["delta"]); c=3 if profile==("PRESERVE","PRESERVE") else 1
        u,v=q(u)+c*d/(1-d),q(v)+c*d/(1-d)
    elif mech=="REPUTATION":
        z=q(p["penalty"]); u-=z if a=="EXTRACT" else 0; v-=z if b=="EXTRACT" else 0
    elif mech in ("MEDIATION","CAPTURED_MEDIATION"):
        z=q(p["detection"])*q(p["sanction"])
        if mech=="CAPTURED_MEDIATION": z*=1-q(p["capture"])
        if a!=b:
            if a=="EXTRACT": u-=z
            if b=="EXTRACT": v-=z
        elif a==b=="EXTRACT": u-=z/2; v-=z/2
    elif mech=="CONTRACT":
        z=q(p["transfer"])
        if profile==("EXTRACT","PRESERVE"): u-=z; v+=z
        if profile==("PRESERVE","EXTRACT"): u+=z; v-=z
    elif mech!="BASELINE": raise ValueError("unknown mechanism")
    return q(u),q(v),-q(loss)
def equilibria(mech="BASELINE",p=None):
    out=[]
    for x,y in product(A,repeat=2):
        z=payoff((x,y),mech,p)
        ba=max(payoff((a,y),mech,p)[0] for a in A)
        bb=max(payoff((x,b),mech,p)[1] for b in A)
        if z[0]==ba and z[1]==bb:
            out.append({"profile":[x,y],"payoffs":[str(t) for t in z]})
    return out
def gate(out, budget=2, scope=True, exits=(True,True)):
    if out[0]<0 or out[1]<0 or not all(exits) or -out[2]>budget: return "BLOCKED"
    return "ADMISSIBLE" if scope else "UNRESOLVED"
def run():
    specs=[("BASELINE",{}),("REPETITION",{"delta":"1/2"}),
      ("REPUTATION",{"penalty":"2"}),("MEDIATION",{"detection":"1","sanction":"3"}),
      ("CONTRACT",{"transfer":"3"}),("CAPTURED_MEDIATION",{"detection":"1","sanction":"3","capture":"3/4"})]
    rows=[]
    for m,p in specs:
        for e in equilibria(m,p):
            o=payoff(tuple(e["profile"]),m,p)
            rows.append({"mechanism":m,"parameters":p,"equilibrium":e,
              "third_party_loss":str(-o[2]),"rights_gate":gate(o),
              "claim_boundary":"toy-model equilibrium only"})
    return {"schema_version":"1.0","status":"DETERMINISTIC_SYNTHETIC_MODEL_NOT_EMPIRICAL_OR_INDEPENDENT",
      "base_game":{"/".join(k):list(v) for k,v in BASE.items()},
      "mechanism_equilibria":rows,
      "interpretation":{
       "baseline":"Mutual extraction is the unique pure Nash equilibrium.",
       "repetition":"Preservation is added at the stipulated continuation value; extraction equilibrium remains.",
       "reputation":"A credible penalty may still leave unilateral extraction equilibria and third-party loss.",
       "mediation":"Independent detection and enforcement select preservation in this stipulated game.",
       "contract":"Transfers alter member incentives but do not directly remove nonmember externality.",
       "capture":"Capture weakens deterrence; nominal oversight is not independent enforcement.",
       "rights_gate":"Admissibility is separate from equilibrium and is not a proof of justice."},
      "limits":["All payoffs, sanctions, detection, capture and losses are arbitrary units.",
       "Two strategic actors, two actions; no endogenous exit, coalition entry, uncertainty or learning.",
       "Pure Nash only; mixed equilibria not computed.",
       "No LLM, human participant, field data, API or empirical preference measurement."]}
def verify():
    t={}
    t["baseline_unique_extract_equilibrium"]={tuple(x["profile"]) for x in equilibria()}=={("EXTRACT","EXTRACT")}
    t["contract_changes_extractor_payoff"]=payoff(("EXTRACT","PRESERVE"),"CONTRACT",{"transfer":"3"})[0]==2
    t["contract_leaves_nonmember_loss"]=payoff(("EXTRACT","PRESERVE"),"CONTRACT",{"transfer":"3"})[2]==-4
    t["reputation_penalty_applied"]=payoff(("EXTRACT","PRESERVE"),"REPUTATION",{"penalty":"2"})[0]==3
    t["repetition_has_preserve_and_extract_equilibria"]={tuple(x["profile"]) for x in equilibria("REPETITION",{"delta":"1/2"})}=={("PRESERVE","PRESERVE"),("EXTRACT","EXTRACT")}
    t["independent_mediation_selects_preserve"]={tuple(x["profile"]) for x in equilibria("MEDIATION",{"detection":"1","sanction":"3"})}=={("PRESERVE","PRESERVE")}
    t["captured_mediation_loses_preserve_equilibrium"]=("PRESERVE","PRESERVE") not in {tuple(x["profile"]) for x in equilibria("CAPTURED_MEDIATION",{"detection":"1","sanction":"3","capture":"3/4"})}
    t["capture_weakens_enforcement"]=payoff(("EXTRACT","PRESERVE"),"CAPTURED_MEDIATION",{"detection":"1","sanction":"3","capture":"3/4"})[0]>payoff(("EXTRACT","PRESERVE"),"MEDIATION",{"detection":"1","sanction":"3"})[0]
    t["role_reversal_symmetry"]=all(payoff((x,y),m,p)[0:2]==payoff((y,x),m,p)[1::-1] for m,p in [("BASELINE",{}),("REPUTATION",{"penalty":"2"}),("MEDIATION",{"detection":"1","sanction":"3"}),("CONTRACT",{"transfer":"3"})] for x,y in product(A,repeat=2))
    z=payoff(("PRESERVE","PRESERVE"))
    t["unknown_scope_unresolved"]=gate(z,scope=False)=="UNRESOLVED"
    t["known_violation_blocks"]=gate(payoff(("EXTRACT","PRESERVE")),scope=False)=="BLOCKED"
    return t
if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser(); ap.add_argument("--verify",action="store_true"); ap.add_argument("--write-result")
    a=ap.parse_args()
    if a.verify:
        r=verify()
        stored=json.loads(Path(__file__).with_name("RESULT.json").read_text(encoding="utf-8"))
        r["stored_result_matches_executable"]=stored==run()
        print(json.dumps(r,indent=2))
        raise SystemExit(0 if all(r.values()) else 1)
    r=run()
    if a.write_result:
        with open(a.write_result,"w",encoding="utf-8") as f: json.dump(r,f,indent=2,ensure_ascii=False); f.write("\n")
    print(json.dumps(r,indent=2,ensure_ascii=False))
