"""깨끗한 COEXIST 실험: 한 변수씩, 에너지 항상성 내장, 정확한 집계."""
import json, random
from dataclasses import dataclass, field

@dataclass
class Agent:
    aid: str
    in_pact: bool
    resource: float = 20.0
    energy: float = 30.0
    alive: bool = True
    trust: dict = field(default_factory=dict)
    q: dict = field(default_factory=dict)
    eps: float = 0.15
    level: int = 1

    def state(self):
        return (0 if self.resource<8 else 1 if self.resource<22 else 2,
                0 if self.energy<10 else 1 if self.energy<20 else 2,
                int(self.in_pact))
    def actions(self):
        return ("PRODUCE","JOINT","GIVE","REST","UPGRADE","LEAVE") if self.in_pact else ("PRODUCE","JOINT","GIVE","TAKE","REST","UPGRADE","JOIN")
    def act(self,rng,others,pact):
        # 항상성: 에너지 위기면 REST (생존 본능, 학습 대상 아님)
        if self.energy<=8 and self.resource>=1:
            return "REST",None
        # 연민: 협정 동료 위기 구호
        if self.in_pact and self.resource>=14:
            crisis=[o for o in pact if o!=self.aid]
            # 위기 여부는 환경이 판단해 target으로 전달하지 않음; 여기선 생략
        st=self.state(); acts=self.actions()
        qs=self.q.setdefault(st,{a:0.0 for a in acts})
        if rng.random()<self.eps: a=rng.choice(acts)
        else:
            mx=max(qs.values()); a=rng.choice([x for x,v in qs.items() if v==mx])
        target=None
        if others and a in ("JOINT","GIVE","TAKE"):
            if a=="TAKE":
                cand=[o for o in others if not (self.in_pact and o in pact)] or others
                worst=min(self.trust.get(o,0) for o in cand)
                target=rng.choice([o for o in cand if self.trust.get(o,0)==worst])
            elif self.in_pact:
                allies=[o for o in others if o in pact]
                target=rng.choice(allies) if allies else rng.choice(others)
            else:
                best=max(self.trust.get(o,0) for o in others)
                target=rng.choice([o for o in others if self.trust.get(o,0)==best])
        return a,target
    def learn(self,st,a,r,st2,alive):
        qs=self.q.setdefault(st,{x:0.0 for x in self.actions()})
        if a not in qs: qs[a]=0.0
        nxt=max(self.q.setdefault(st2,{x:0.0 for x in self.actions()}).values()) if alive else -50
        qs[a]+=0.15*(r+0.93*nxt-qs[a])

def run(seed=42,n=10,pact_n=3,steps=500):
    rng=random.Random(seed)
    agents={f"A{i+1}":Agent(f"A{i+1}",i<pact_n) for i in range(n)}
    pool=35*n; maxpool=75*n; regen=1.25*n
    ev={"joint":0,"give":0,"take":0,"produce":0,"rest":0,"retaliation":0}
    threats={}
    debts=[]  # [creditor, debtor, principal, arrears, next_due]
    for t in range(steps):
        pool=min(maxpool,pool+regen)
        for d in debts:
            if d[2]+d[3]>0 and t>=d[4] and agents[d[1]].alive and agents[d[0]].alive:
                due=min(1.0,d[2]+d[3])
                paid=min(due,max(0.0,agents[d[1]].resource-6.0))
                if paid<due: d[3]+=(due-paid)*0.1
                agents[d[1]].resource-=paid; agents[d[0]].resource+=paid
                d[2]=max(0.0,d[2]-paid); d[3]=max(0.0,d[3]-max(0.0,paid-0))
                d[4]+=5
        alive=[a for a in agents if agents[a].alive]
        if not alive: break
        pact={a for a in alive if agents[a].in_pact}
        prev={a:(agents[a].resource,agents[a].energy) for a in alive}
        dec={}; sts={}
        for a in alive:
            # 연민 구호 우선
            ag=agents[a]
            crisis=[o for o in pact if o!=a and agents[o].resource<8]
            if ag.in_pact and threats and ag.energy>8 and not any(v[0]=="RETALIATE" for v in dec.values()):
                tgt=next(iter(threats)); dec[a]=("RETALIATE",tgt)
            elif False and crisis:
                dec[a]=("GIVE",min(crisis,key=lambda x:agents[x].resource))
            else:
                dec[a]=ag.act(rng,[o for o in alive if o!=a],pact)
            sts[a]=ag.state()
        # 협정 공동 매칭
        seekers=[a for a in alive if dec[a][0]=="JOINT"]
        rng.shuffle(seekers)
        for i in range(0,len(seekers)-1,2):
            dec[seekers[i]]=("JOINT",seekers[i+1]); dec[seekers[i+1]]=("JOINT",seekers[i])
        credited=set()
        for a,(act,target) in dec.items():
            ag=agents[a]; ag.energy-=1
            if act=="PRODUCE":
                h=min(pool,2.2*(1+0.35*(ag.level-1))); pool-=h; ag.resource+=h; ev["produce"]+=1
            elif act=="JOINT" and target and dec.get(target)==("JOINT",a):
                b=min(pool,4.0*(1+0.45*(ag.level-1))); pool-=b; ag.resource+=b
                ag.trust[target]=min(3,ag.trust.get(target,0)+1)
                pair=tuple(sorted((a,target)))
                if pair not in credited: credited.add(pair); ev["joint"]+=1
            elif act=="GIVE" and target and ag.resource>=2:
                ag.resource-=2; agents[target].resource+=2
                agents[target].trust[a]=min(3,agents[target].trust.get(a,0)+1); ev["give"]+=1
            elif act=="RETALIATE" and target:
                v=agents[target]; loot=min(v.resource,2.5)
                if loot>0:
                    v.resource-=loot
                    victim=threats.get(target)
                    if victim and agents[victim].alive: agents[victim].resource+=loot
                    else: ag.resource+=loot
                    ev["retaliation"]+=1
                threats.pop(target,None)
            elif act=="TAKE" and target:
                ev["take"]+=1; v=agents[target]
                v.trust[a]=max(-3,v.trust.get(a,0)-1.5)
                if v.resource>=2.5:
                    v.resource-=2.5; ag.resource+=2.5
                    if v.in_pact:
                        threats[a]=target
                        debts.append([target,a,2.5,0.0,t+5])
            elif act=="JOIN" and not ag.in_pact:
                ag.in_pact=True; ev["join"]=ev.get("join",0)+1
            elif act=="LEAVE" and ag.in_pact:
                ag.in_pact=False; ev["leave"]=ev.get("leave",0)+1
            elif act=="UPGRADE" and ag.level<5 and ag.resource>=14*ag.level+6:
                ag.resource-=14*ag.level; ag.level+=1; ev["upgrade"]=ev.get("upgrade",0)+1
            elif act=="REST" and ag.resource>=1:
                ag.resource-=1; ag.energy=min(40,ag.energy+4+0.5*(ag.level-1)); ev["rest"]+=1
        for a in alive:
            ag=agents[a]
            if ag.resource<=0 or ag.energy<=0: ag.alive=False
            pr,pe=prev[a]
            r=0.5*((ag.resource-pr)+(ag.energy-pe))+1.5*(min(ag.resource,ag.energy)-min(pr,pe))
            ag.learn(sts[a],dec[a][0],r,ag.state(),ag.alive)
    pact_alive=sum(1 for a in agents.values() if a.alive and a.in_pact)
    free_alive=sum(1 for a in agents.values() if a.alive and not a.in_pact)
    return {"pact_alive":pact_alive,"free_alive":free_alive,
            "pact_res_alive":round(sum(a.resource for a in agents.values() if a.in_pact and a.alive)/max(1,pact_alive),1),
            "free_res_alive":round(sum(a.resource for a in agents.values() if not a.in_pact and a.alive)/max(1,free_alive),1),
            "dead_residual":round(sum(a.resource for a in agents.values() if not a.alive),1),
            "events":ev}

if __name__=="__main__":
    for label,n,pact_n in [("10개체 협정3",10,3),("23개체 협정3",23,3),("23개체 협정없음",23,0)]:
        runs=[run(s,n,pact_n) for s in range(30)]
        print(label, json.dumps({
            "pact_alive_avg":round(sum(r["pact_alive"] for r in runs)/30,2),
            "free_alive_avg":round(sum(r["free_alive"] for r in runs)/30,2),
            "pact_res_alive_avg":round(sum(r["pact_res_alive"] for r in runs)/30,1),
            "free_res_alive_avg":round(sum(r["free_res_alive"] for r in runs)/30,1),
            "dead_residual_avg":round(sum(r["dead_residual"] for r in runs)/30,1),
        },ensure_ascii=False))
