import json, statistics, math
from coexist_scarcity_v1 import run
VARIANTS=[
 ("baseline",{}),
 ("no_auto_rescue",{"auto_rescue":False}),
 ("no_auto_retaliation",{"auto_retaliation":False}),
 ("no_debt",{"debt":False}),
 ("no_join_leave",{"join_leave":False}),
 ("no_forced_rest",{"forced_rest":False}),
 ("all_off",{"auto_rescue":False,"auto_retaliation":False,"debt":False,"join_leave":False,"forced_rest":False}),
]
def stats(vals):
    m=statistics.mean(vals); sd=statistics.pstdev(vals)
    return {"mean":round(m,3),"sd":round(sd,3),"ci95_half":round(1.96*sd/math.sqrt(len(vals)),3),"min":min(vals),"max":max(vals)}
out=[]
for scale in [0.1,0.05]:
 for label,kw in VARIANTS:
  rs=[run(s,steps=2000,regen_scale=scale,**kw) for s in range(30)]
  rec={"regen_scale":scale,"regen_per_agent_turn":1.25*scale,"variant":label,"seeds":"0-29","steps":2000,
   "total_alive":stats([r['pact']['alive']+r['free']['alive'] for r in rs]),
   "pact_alive":stats([r['pact']['alive'] for r in rs]),
   "free_alive":stats([r['free']['alive'] for r in rs]),
   "founders_alive":stats([r['founders_alive'] for r in rs]),
   "both_alive_runs":sum(r['pact']['alive']>0 and r['free']['alive']>0 for r in rs),
   "pact_extinct_runs":sum(r['pact']['alive']==0 for r in rs),
   "free_extinct_runs":sum(r['free']['alive']==0 for r in rs),
   "all_extinct_runs":sum(r['pact']['alive']+r['free']['alive']==0 for r in rs),
   "give_mean":round(statistics.mean(r['events']['give'] for r in rs),1),
   "take_mean":round(statistics.mean(r['events']['take'] for r in rs),1),
   "join_mean":round(statistics.mean(r['events']['join'] for r in rs),1),
   "leave_mean":round(statistics.mean(r['events']['leave'] for r in rs),1),
   "raw":rs}
  out.append(rec)
  print(scale,label,rec["total_alive"]["mean"],rec["pact_alive"]["mean"],rec["free_alive"]["mean"],"both",rec["both_alive_runs"],"founders",rec["founders_alive"]["mean"],flush=True)
with open("scarcity_result.json","w") as f: json.dump(out,f,ensure_ascii=False,indent=1)
