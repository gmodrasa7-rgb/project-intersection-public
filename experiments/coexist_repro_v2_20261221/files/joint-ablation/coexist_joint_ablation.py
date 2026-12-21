"""COEXIST 고지능 실험 v3 — v2 기준선에서 제도 요소 하나씩 제거(ablation).

질문: 자동 구호·자동 보복·채무·가입/탈퇴·강제 REST 중 무엇이 공존을 유지하는가?
기준선은 coexist_high_intel_v2.py와 동일(헌법2+자유30, 2000턴, 시드 0-29).
각 변형은 요소 하나만 끈다. all_off는 전부 끈 음성 대조(복합 변경이라 귀속 불가).
- auto_rescue=False: 위기 시 자동 GIVE 제거 (자발 GIVE 행동은 유지)
- auto_retaliation=False: 위협 시 자동 RETALIATE 제거 (채무는 유지)
- debt=False: TAKE 시 채무 생성 제거 (보복 위협은 유지)
- join_leave=False: JOIN/LEAVE 행동 자체 제거 (소속 고정)
- forced_rest=False: 에너지<=8 강제 REST 제거 (자발 REST는 유지)
- 결정성 수정: v2는 set 순회 순서(PYTHONHASHSEED)에 따라 같은 시드도 결과가
  달라졌다. 위기 목록과 위협 선택을 정렬해 프로세스 간 재현 가능하게 했다.
원본 v2 설명: COEXIST 고지능 실험 v2 — 재현 영수증 포함, 알려진 회계 오류 수정.

v1(coexist_high_intel.py) 대비 변경은 아래뿐이며, 나머지는 동일하다.
1. 채무 상환 이중차감 수정: 상환액은 연체금 먼저, 남은 금액만 원금에서 차감한다.
   (v1은 원금과 연체금 양쪽에서 같은 금액을 차감했다.)
   debt_bug=True 로 v1 동작을 재현해 비교할 수 있다.
2. 실행 설정을 파일 안에 명시: 헌법 2 + 자유 30 = 32개체, 500/2000턴, 시드 30개.
   (v1의 __main__은 10/23개체 500턴이라 보고 수치와 일치하지 않았다.)
3. 자원 집계 분리: 총자원(total)과 생존자 1인당 평균(per_capita)을 따로 기록.
   v1의 pact_res_alive/free_res_alive는 1인당 평균이었다.
4. 최초 협정 구성원 생존과 최종 소속 인원을 분리 기록. 가입/탈퇴 횟수 기록.

유지되는 구조(의도된 제도 묶음, 순수 자발 협력이 아님):
- 협정 내부 위기 시 자동 구호(GIVE), 위협 시 자동 보복(RETALIATE)
- 에너지 위기 시 강제 REST, 협정원은 TAKE 불가, 자유 개체는 TAKE 가능
- JOINT는 개체당 최대 4.0 (쌍 합계 최대 8.0). joint_per_agent=2.0 변형으로
  쌍 합계 4.0인 경우의 민감도를 함께 측정한다.
- "지능"은 eps=0.08, gamma=0.99, lr=0.2 인 Q-learning이다.
  상태 표현은 (자원 3단계, 에너지 3단계, 소속)뿐이라 상대 모델링·계획은 없다.
"""
import json
import random
from dataclasses import dataclass, field

CONFIG = {
    "n": 32, "pact_n": 2, "seeds": list(range(30)),
    "eps": 0.08, "gamma": 0.99, "lr": 0.2,
    "steps_list": [500, 2000],
}


@dataclass
class Agent:
    aid: str
    in_pact: bool
    resource: float = 20.0
    energy: float = 30.0
    alive: bool = True
    trust: dict = field(default_factory=dict)
    q: dict = field(default_factory=dict)
    eps: float = 0.08
    level: int = 1
    allow_join: bool = True
    allow_leave: bool = True
    no_take_ever: bool = False
    forced_rest: bool = True
    no_voluntary_give: bool = False
    no_joint: bool = False

    def state(self):
        return (0 if self.resource < 8 else 1 if self.resource < 22 else 2,
                0 if self.energy < 10 else 1 if self.energy < 20 else 2,
                int(self.in_pact))

    def actions(self):
        give = () if self.no_voluntary_give else ("GIVE",)
        joint = () if self.no_joint else ("JOINT",)
        if self.in_pact:
            base = ("PRODUCE",) + joint + give + ("REST", "UPGRADE")
            return base + ("LEAVE",) if self.allow_leave else base
        base = ("PRODUCE",) + joint + give + ("REST", "UPGRADE") if self.no_take_ever else ("PRODUCE",) + joint + give + ("TAKE", "REST", "UPGRADE")
        return base + ("JOIN",) if self.allow_join else base

    def act(self, rng, others, pact):
        if self.forced_rest and self.energy <= 8 and self.resource >= 1:
            return "REST", None
        st = self.state()
        acts = self.actions()
        qs = self.q.setdefault(st, {a: 0.0 for a in acts})
        if rng.random() < self.eps:
            a = rng.choice(acts)
        else:
            # 자동 구호 GIVE가 Q표에 학습돼 있어도 novol에서는 자발 선택 금지
            cand = {x: v for x, v in qs.items()
                    if not (self.no_voluntary_give and x == "GIVE")
                    and not (self.no_joint and x == "JOINT")}
            mx = max(cand.values())
            a = rng.choice([x for x, v in cand.items() if v == mx])
        target = None
        if others and a in ("JOINT", "GIVE", "TAKE"):
            if a == "TAKE":
                cand = [o for o in others if not (self.in_pact and o in pact)] or others
                worst = min(self.trust.get(o, 0) for o in cand)
                target = rng.choice([o for o in cand if self.trust.get(o, 0) == worst])
            elif self.in_pact:
                allies = [o for o in others if o in pact]
                target = rng.choice(allies) if allies else rng.choice(others)
            else:
                best = max(self.trust.get(o, 0) for o in others)
                target = rng.choice([o for o in others if self.trust.get(o, 0) == best])
        return a, target

    def learn(self, st, a, r, st2, alive, lr=0.2, gamma=0.99):
        qs = self.q.setdefault(st, {x: 0.0 for x in self.actions()})
        if a not in qs:
            qs[a] = 0.0
        nxt = max(self.q.setdefault(st2, {x: 0.0 for x in self.actions()}).values()) \
            if alive else -50
        qs[a] += lr * (r + gamma * nxt - qs[a])


def run(seed=42, n=32, pact_n=2, steps=2000, eps=0.08, gamma=0.99, lr=0.2,
        debt_bug=False, joint_per_agent=4.0, auto_rescue=True,
        auto_retaliation=True, debt=True, allow_join=True, allow_leave=True, forced_rest=True, regen_scale=1.0, leave_no_take=False, leave_keep_rescue=False, rescue_mode=None, no_take_all=False, no_voluntary_give=False, no_joint=False):
    rng = random.Random(seed)
    agents = {f"A{i+1}": Agent(f"A{i+1}", i < pact_n, eps=eps,
                               allow_join=allow_join, allow_leave=allow_leave, forced_rest=forced_rest,
                               no_take_ever=(no_take_all or (leave_no_take and i < pact_n)), no_voluntary_give=no_voluntary_give, no_joint=no_joint)
              for i in range(n)}
    initial_pact_cohort = {f"A{i+1}" for i in range(pact_n)}
    founders = {f"A{i+1}" for i in range(pact_n)}
    pool = 35 * n
    maxpool = 75 * n
    regen = 1.25 * n * regen_scale
    ev = {"joint": 0, "give": 0, "give_auto": 0, "give_voluntary": 0, "take": 0, "produce": 0, "rest": 0,
          "retaliation": 0, "join": 0, "leave": 0, "upgrade": 0}
    threats = {}
    debts = []  # [creditor, debtor, principal, arrears, next_due]
    debt_recovered = 0.0
    for t in range(steps):
        pool = min(maxpool, pool + regen)
        for d in debts:
            if d[2] + d[3] > 0 and t >= d[4] and agents[d[1]].alive and agents[d[0]].alive:
                due = min(1.0, d[2] + d[3])
                paid = min(due, max(0.0, agents[d[1]].resource - 6.0))
                if paid < due:
                    d[3] += (due - paid) * 0.1
                agents[d[1]].resource -= paid
                agents[d[0]].resource += paid
                debt_recovered += paid
                if debt_bug:  # v1 동작: 원금·연체금 양쪽에서 차감
                    d[2] = max(0.0, d[2] - paid)
                    d[3] = max(0.0, d[3] - paid)
                else:  # 수정: 연체금 먼저, 나머지만 원금
                    to_arrears = min(d[3], paid)
                    d[3] -= to_arrears
                    d[2] = max(0.0, d[2] - (paid - to_arrears))
                d[4] += 5
        alive = [a for a in agents if agents[a].alive]
        if not alive:
            break
        pact = {a for a in alive if agents[a].in_pact}
        prev = {a: (agents[a].resource, agents[a].energy) for a in alive}
        dec = {}
        sts = {}
        auto_givers = set()
        for a in alive:
            ag = agents[a]
            mode = rescue_mode or ("closed" if leave_keep_rescue else "pact")
            if mode == "open":
                rescue_pool = set(alive); donor_ok = True
            elif mode == "closed":
                rescue_pool = initial_pact_cohort; donor_ok = a in initial_pact_cohort
            else:
                rescue_pool = pact; donor_ok = ag.in_pact
            crisis = sorted(o for o in rescue_pool if o != a and agents[o].alive and agents[o].resource < 8)
            if auto_retaliation and ag.in_pact and threats and ag.energy > 8 and \
                    not any(v[0] == "RETALIATE" for v in dec.values()):
                dec[a] = ("RETALIATE", sorted(threats)[0])
            elif auto_rescue and donor_ok and ag.resource >= 14 and crisis:
                dec[a] = ("GIVE", min(crisis, key=lambda x: agents[x].resource)); auto_givers.add(a)
            else:
                dec[a] = ag.act(rng, [o for o in alive if o != a], pact)
            sts[a] = ag.state()
        seekers = [a for a in alive if dec[a][0] == "JOINT"]
        rng.shuffle(seekers)
        for i in range(0, len(seekers) - 1, 2):
            dec[seekers[i]] = ("JOINT", seekers[i + 1])
            dec[seekers[i + 1]] = ("JOINT", seekers[i])
        credited = set()
        for a, (act, target) in dec.items():
            ag = agents[a]
            ag.energy -= 1
            if act == "PRODUCE":
                h = min(pool, 2.2 * (1 + 0.35 * (ag.level - 1)))
                pool -= h
                ag.resource += h
                ev["produce"] += 1
            elif act == "JOINT" and target and dec.get(target) == ("JOINT", a):
                b = min(pool, joint_per_agent * (1 + 0.45 * (ag.level - 1)))
                pool -= b
                ag.resource += b
                ag.trust[target] = min(3, ag.trust.get(target, 0) + 1)
                pair = tuple(sorted((a, target)))
                if pair not in credited:
                    credited.add(pair)
                    ev["joint"] += 1
            elif act == "GIVE" and target and ag.resource >= 2:
                ag.resource -= 2
                agents[target].resource += 2
                agents[target].trust[a] = min(3, agents[target].trust.get(a, 0) + 1)
                ev["give"] += 1
                ev["give_auto" if a in auto_givers else "give_voluntary"] += 1
            elif act == "RETALIATE" and target:
                v = agents[target]
                loot = min(v.resource, 2.5)
                if loot > 0:
                    v.resource -= loot
                    victim = threats.get(target)
                    if victim and agents[victim].alive:
                        agents[victim].resource += loot
                    else:
                        ag.resource += loot
                    ev["retaliation"] += 1
                threats.pop(target, None)
            elif act == "TAKE" and target:
                ev["take"] += 1
                v = agents[target]
                v.trust[a] = max(-3, v.trust.get(a, 0) - 1.5)
                if v.resource >= 2.5:
                    v.resource -= 2.5
                    ag.resource += 2.5
                    if v.in_pact:
                        threats[a] = target
                        if debt:
                            debts.append([target, a, 2.5, 0.0, t + 5])
            elif act == "JOIN" and not ag.in_pact:
                ag.in_pact = True
                ev["join"] += 1
            elif act == "LEAVE" and ag.in_pact:
                ag.in_pact = False
                ev["leave"] += 1
            elif act == "UPGRADE" and ag.level < 5 and ag.resource >= 14 * ag.level + 6:
                ag.resource -= 14 * ag.level
                ag.level += 1
                ev["upgrade"] += 1
            elif act == "REST" and ag.resource >= 1:
                ag.resource -= 1
                ag.energy = min(40, ag.energy + 4 + 0.5 * (ag.level - 1))
                ev["rest"] += 1
        for a in alive:
            ag = agents[a]
            if ag.resource <= 0 or ag.energy <= 0:
                ag.alive = False
            pr, pe = prev[a]
            r = 0.5 * ((ag.resource - pr) + (ag.energy - pe)) \
                + 1.5 * (min(ag.resource, ag.energy) - min(pr, pe))
            ag.learn(sts[a], dec[a][0], r, ag.state(), ag.alive, lr=lr, gamma=gamma)

    def group(in_pact):
        members = [a for a in agents.values() if a.alive and a.in_pact == in_pact]
        total = sum(a.resource for a in members)
        return {"alive": len(members), "res_total": round(total, 1),
                "res_per_capita": round(total / max(1, len(members)), 1)}

    def cohort(initial_pact):
        ids=[f"A{i+1}" for i in range(n) if (i<pact_n)==initial_pact]
        return {"alive":sum(1 for a in ids if agents[a].alive),
                "alive_in_pact":sum(1 for a in ids if agents[a].alive and agents[a].in_pact),
                "alive_in_free":sum(1 for a in ids if agents[a].alive and not agents[a].in_pact),
                "dead":sum(1 for a in ids if not agents[a].alive)}
    return {
        "pact": group(True), "free": group(False),
        "cohort_initial_pact": cohort(True), "cohort_initial_free": cohort(False),
        "total_alive": sum(1 for a in agents.values() if a.alive),
        "founders_alive": sum(1 for a in founders if agents[a].alive),
        "founders_alive_in_pact": sum(
            1 for a in founders if agents[a].alive and agents[a].in_pact),
        "dead_residual": round(sum(a.resource for a in agents.values() if not a.alive), 1),
        "debt_outstanding": round(sum(d[2] + d[3] for d in debts), 1),
        "debt_recovered": round(debt_recovered, 1),
        "events": ev,
    }


def summarize(label, steps, **kw):
    runs = [run(s, steps=steps, **kw) for s in CONFIG["seeds"]]
    m = len(runs)
    avg = lambda f: round(sum(f(r) for r in runs) / m, 2)
    sd = lambda f: round((sum((f(r) - sum(f(x) for x in runs) / m) ** 2
                              for r in runs) / m) ** 0.5, 2)
    return {
        "label": label, "steps": steps, "seeds": m, **kw,
        "pact_alive": avg(lambda r: r["pact"]["alive"]),
        "free_alive": avg(lambda r: r["free"]["alive"]),
        "pact_res_total": avg(lambda r: r["pact"]["res_total"]),
        "free_res_total": avg(lambda r: r["free"]["res_total"]),
        "pact_res_per_capita": avg(lambda r: r["pact"]["res_per_capita"]),
        "free_res_per_capita": avg(lambda r: r["free"]["res_per_capita"]),
        "founders_alive": avg(lambda r: r["founders_alive"]),
        "founders_alive_in_pact": avg(lambda r: r["founders_alive_in_pact"]),
        "join": avg(lambda r: r["events"]["join"]),
        "leave": avg(lambda r: r["events"]["leave"]),
        "take": avg(lambda r: r["events"]["take"]),
        "retaliation": avg(lambda r: r["events"]["retaliation"]),
        "give": avg(lambda r: r["events"]["give"]),
        "debt_outstanding": avg(lambda r: r["debt_outstanding"]),
        "debt_recovered": avg(lambda r: r["debt_recovered"]),
        "pact_alive_sd": sd(lambda r: r["pact"]["alive"]),
        "free_alive_sd": sd(lambda r: r["free"]["alive"]),
        "pact_extinct_runs": sum(1 for r in runs if r["pact"]["alive"] == 0),
        "free_extinct_runs": sum(1 for r in runs if r["free"]["alive"] == 0),
        "both_alive_runs": sum(1 for r in runs
                               if r["pact"]["alive"] > 0 and r["free"]["alive"] > 0),
    }


if __name__ == "__main__":
    import statistics
    SEEDS=list(range(7000,7030)); SCALES=[0.1,0.05]
    BASE={"allow_join":False,"allow_leave":True,"rescue_mode":"open","no_take_all":True,"no_voluntary_give":True}
    CONDS={"learn_joint":dict(BASE),
           "learn_nojoint":dict(BASE,no_joint=True),
           "random_joint":dict(BASE,eps=1.0),
           "random_nojoint":dict(BASE,eps=1.0,no_joint=True)}
    raw={}
    for scale in SCALES:
        for name,kw in CONDS.items():
            runs=[run(s,n=32,pact_n=16,steps=2000,regen_scale=scale,**kw) for s in SEEDS]
            raw[f"{scale}|{name}"]=runs
            for r in runs:
                assert r["cohort_initial_pact"]["alive"]+r["cohort_initial_free"]["alive"]==r["total_alive"]
                for c in ("cohort_initial_pact","cohort_initial_free"):
                    assert r[c]["alive_in_pact"]+r[c]["alive_in_free"]==r[c]["alive"]
                    assert r[c]["alive"]+r[c]["dead"]==16
                assert r["events"]["take"]==0
                assert r["events"]["give_voluntary"]==0
                if CONDS[name].get("no_joint"): assert r["events"]["joint"]==0
    with open("coexist_joint_ablation_result.json","w") as f:
        json.dump({"seeds":SEEDS,"scales":SCALES,"conds":CONDS,"raw":raw},f)
    def mean(xs): return sum(xs)/len(xs)
    def paired_diff(d):
        m=mean(d); sd=statistics.stdev(d) if len(d)>1 else 0.0
        half=2.045*sd/(len(d)**0.5)
        return {"diff":round(m,3),"ci95_t":[round(m-half,3),round(m+half,3)],"sd_diff":round(sd,3)}
    keys={"total":lambda r:r["total_alive"],
          "cohort_pact":lambda r:r["cohort_initial_pact"]["alive"],
          "cohort_free":lambda r:r["cohort_initial_free"]["alive"]}
    for scale in SCALES:
        print(f"=== scale {scale} ===")
        for name in CONDS:
            runs=raw[f"{scale}|{name}"]
            print(name, json.dumps({
              "total":round(mean([r["total_alive"] for r in runs]),2),
              "cohort_pact_alive":round(mean([r["cohort_initial_pact"]["alive"] for r in runs]),2),
              "cohort_free_alive":round(mean([r["cohort_initial_free"]["alive"] for r in runs]),2),
              "final_pact":round(mean([r["pact"]["alive"] for r in runs]),2),
              "leave":round(mean([r["events"]["leave"] for r in runs]),1),
              "give_auto":round(mean([r["events"]["give_auto"] for r in runs]),1),
              "produce":round(mean([r["events"]["produce"] for r in runs]),1),
              "joint_pairs":round(mean([r["events"]["joint"] for r in runs]),1),
              "rest":round(mean([r["events"]["rest"] for r in runs]),1),
              "upgrade":round(mean([r["events"]["upgrade"] for r in runs]),1),
              "both_cohorts_alive_runs":sum(1 for r in runs if r["cohort_initial_pact"]["alive"]>0 and r["cohort_initial_free"]["alive"]>0),
            },ensure_ascii=False))
        for a,b in [("random_joint","learn_joint"),("random_nojoint","learn_nojoint"),
                    ("learn_nojoint","learn_joint"),("random_nojoint","random_joint")]:
            print(f"paired {a}-{b}", json.dumps({k:paired_diff([f(x)-f(y) for x,y in zip(raw[f"{scale}|{a}"],raw[f"{scale}|{b}"])]) for k,f in keys.items()},ensure_ascii=False))
        for k,f in keys.items():
            inter=[(f(rn)-f(ln))-(f(rj)-f(lj)) for rn,ln,rj,lj in zip(
                raw[f"{scale}|random_nojoint"],raw[f"{scale}|learn_nojoint"],
                raw[f"{scale}|random_joint"],raw[f"{scale}|learn_joint"])]
            print(f"interaction {k}", json.dumps(paired_diff(inter),ensure_ascii=False))
