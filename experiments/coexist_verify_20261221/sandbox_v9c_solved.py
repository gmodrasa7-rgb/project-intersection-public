import json
import random
from dataclasses import dataclass, field

INITIAL_PACT = {"A1", "A2", "A3"}

@dataclass
class DamageClaim:
    claim_id: int
    t_occurred: int
    attacker_id: str
    victim_id: str
    stolen_amount: float
    recovered_amount: float = 0.0
    compensation_paid: float = 0.0
    retaliation_cost: float = 0.0
    active_ticks: int = 4

    @property
    def remaining_damage(self) -> float:
        # 보복 비용 포함 배상: 약탈액 + 보복 비용 - 반환 - 배상
        return max(0.0, round(self.stolen_amount + min(self.retaliation_cost, self.stolen_amount) - self.recovered_amount - self.compensation_paid, 4))

    @property
    def net_compensation(self) -> float:
        return round(self.recovered_amount + self.compensation_paid, 4)

@dataclass
class CoexistAgentV9:
    agent_id: str
    in_pact: bool
    resource: float = 20.0
    energy: float = 20.0
    atk_lv: int = 1
    def_lv: int = 1
    prod_lv: int = 1
    max_lv: int = 5
    alive: bool = True
    trust: dict[str, float] = field(default_factory=dict)
    q_table: dict[tuple, dict[str, float]] = field(default_factory=dict)
    epsilon: float = 0.16
    lr: float = 0.15
    gamma: float = 0.93
    pre_join_contrib: float = 0.0
    post_join_rescue_recv: float = 0.0
    in_pact_contrib: float = 0.0
    in_pact_recv: float = 0.0
    join_count: int = 0
    leave_count: int = 0
    last_joined_t: int = -999
    last_action: str = "NONE"
    attacked_ally_count: int = 0
    sanctioned_until_t: int = -1

    @property
    def attack_power(self) -> float:
        return 2.0 + 1.2 * (self.atk_lv - 1)

    @property
    def defense_power(self) -> float:
        return 1.8 + 1.3 * (self.def_lv - 1)

    @property
    def prod_multiplier(self) -> float:
        return 1.0 + 0.35 * (self.prod_lv - 1)

    def upg_cost(self, lv: int) -> float:
        return 14.0 * lv

    def get_state(self, pact_size: int, treasury: float, has_open_claim: bool) -> tuple:
        r_bin = 0 if self.resource < 8.0 else (1 if self.resource < 22.0 else 2)
        e_bin = 0 if self.energy < 6.0 else (1 if self.energy < 18.0 else 2)
        p_bin = 0 if pact_size == 0 else (1 if pact_size < 8 else 2)
        t_bin = int(self.in_pact and treasury >= 15.0)
        return (r_bin, e_bin, self.atk_lv, self.def_lv, self.prod_lv, int(self.in_pact), p_bin, t_bin, int(has_open_claim))

    def _allowed_actions(self, t: int) -> tuple[str, ...]:
        if self.in_pact:
            return ("PRODUCE", "JOINT_TASK", "GIVE", "REST", "UPG_ATK", "UPG_DEF", "UPG_PROD", "LEAVE_PACT")
        if t < self.sanctioned_until_t:
            return ("PRODUCE", "JOINT_TASK", "GIVE", "TAKE", "REST", "UPG_ATK", "UPG_DEF", "UPG_PROD")
        return ("PRODUCE", "JOINT_TASK", "GIVE", "TAKE", "REST", "UPG_ATK", "UPG_DEF", "UPG_PROD", "JOIN_PACT")

    def _qs(self, state: tuple, t: int) -> dict[str, float]:
        allowed = self._allowed_actions(t)
        if state not in self.q_table:
            self.q_table[state] = {a: 0.0 for a in allowed}
        return {a: self.q_table[state].get(a, 0.0) for a in allowed}

    def act(self, rng: random.Random, t: int, agents: dict[str, "CoexistAgentV9"], pact_ids: set[str], treasury: float, has_open_claim: bool) -> tuple[str, str | None, tuple]:
        if not self.alive:
            return "DEAD", None, (-1,) * 9
        others = [aid for aid, ag in agents.items() if ag.alive and aid != self.agent_id]
        state = self.get_state(len(pact_ids), treasury, has_open_claim)
        qs = self._qs(state, t)
        if self.in_pact and self.resource >= 14.0 and self.energy >= 5.0:
            crisis = [aid for aid in pact_ids if aid != self.agent_id and agents[aid].alive and agents[aid].resource < 8.0]
            if crisis:
                target = min(crisis, key=lambda x: agents[x].resource)
                return "GIVE", target, state
        allowed = list(qs.keys())
        if rng.random() < self.epsilon:
            action = rng.choice(allowed)
        else:
            mx = max(qs.values())
            action = rng.choice([a for a, q in qs.items() if q == mx])
        target = None
        if others and action in ("JOINT_TASK", "GIVE", "TAKE"):
            if self.in_pact and action in ("JOINT_TASK", "GIVE"):
                allies = [o for o in others if o in pact_ids]
                target = rng.choice(allies) if allies else rng.choice(others)
            elif action in ("JOINT_TASK", "GIVE"):
                best = max(self.trust.get(o, 0.0) for o in others)
                target = rng.choice([o for o in others if self.trust.get(o, 0.0) == best])
            else:
                worst = min(self.trust.get(o, 0.0) for o in others)
                target = rng.choice([o for o in others if self.trust.get(o, 0.0) == worst])
        return action, target, state

    def learn(self, state: tuple, action: str, reward: float, next_state: tuple, alive_after: bool, t: int) -> None:
        if state not in self.q_table:
            self._qs(state, t)
        if action not in self.q_table[state]:
            self.q_table[state][action] = 0.0
        nxt = max(self._qs(next_state, t).values()) if alive_after else -50.0
        self.q_table[state][action] += self.lr * (reward + self.gamma * nxt - self.q_table[state][action])

class CoexistSandboxV9:
    def __init__(self, seed: int = 42, restitution_enabled: bool = True) -> None:
        self.rng = random.Random(seed)
        self.restitution_enabled = restitution_enabled
        self.total_agents = 23
        self.world_pool = 35.0 * self.total_agents
        self.max_pool = 75.0 * self.total_agents
        self.regen_rate = 1.25 * self.total_agents
        self.treasury = 15.0
        self.agents: dict[str, CoexistAgentV9] = {}
        for i in range(self.total_agents):
            aid = f"A{i+1}"
            is_init = aid in INITIAL_PACT
            self.agents[aid] = CoexistAgentV9(
                agent_id=aid,
                in_pact=is_init,
                join_count=1 if is_init else 0,
                last_joined_t=0 if is_init else -999,
            )
        self.claims: list[DamageClaim] = []
        self.attacker_offense_count: dict[str, int] = {}
        self.abuse_events: list[dict] = []
        self.sanction_events: list[dict] = []
        self.logs: list[dict] = []

    def _evaluate_departure_abuse(self, t: int, ag: CoexistAgentV9) -> None:
        net_extract = (ag.post_join_rescue_recv + ag.in_pact_recv) - ag.in_pact_contrib
        short_stay = (t - ag.last_joined_t) <= 12
        is_abuse = (net_extract >= 8.0 and short_stay) or (ag.attacked_ally_count > 0)
        self.abuse_events.append({
            "t": t, "agent_id": ag.agent_id, "is_founder": ag.agent_id in INITIAL_PACT,
            "net_damage": round(max(0.0, net_extract), 2), "flagged_abuse": is_abuse,
        })
        if is_abuse and ag.agent_id not in INITIAL_PACT:
            ag.sanctioned_until_t = t + 40
            self.sanction_events.append({"t": t, "agent_id": ag.agent_id, "until": t + 40})

    def step(self, t: int) -> dict:
        self.world_pool = min(self.max_pool, self.world_pool + self.regen_rate)
        alive_ids = [aid for aid, ag in self.agents.items() if ag.alive]
        pact_ids = {aid for aid in alive_ids if self.agents[aid].in_pact}
        prev = {aid: (ag.resource, ag.energy, ag.atk_lv + ag.def_lv + ag.prod_lv) for aid, ag in self.agents.items()}
        open_victims = {c.victim_id for c in self.claims if c.remaining_damage > 0 and c.active_ticks > 0}
        decisions, states = {}, {}
        for aid in alive_ids:
            act, target, st = self.agents[aid].act(self.rng, t, self.agents, pact_ids, self.treasury, aid in open_victims)
            decisions[aid] = (act, target)
            states[aid] = st
        pact_joint = [aid for aid in alive_ids if aid in pact_ids and decisions[aid][0] == "JOINT_TASK"]
        self.rng.shuffle(pact_joint)
        for i in range(0, len(pact_joint) - 1, 2):
            a, b = pact_joint[i], pact_joint[i + 1]
            decisions[a] = ("JOINT_TASK", b)
            decisions[b] = ("JOINT_TASK", a)
        ev = {"def_attempts": 0, "def_blocks": 0, "retaliations": 0, "total_takes": 0, "joins": 0, "leaves": 0}
        for aid, (act, target) in decisions.items():
            ag = self.agents[aid]
            ag.energy -= 1.0
            if act == "JOIN_PACT" and not ag.in_pact and t >= ag.sanctioned_until_t:
                ag.in_pact = True
                ag.join_count += 1
                ag.last_joined_t = t
                ag.post_join_rescue_recv = 0.0
                ag.in_pact_contrib = 0.0
                ag.in_pact_recv = 0.0
                pact_ids.add(aid)
                ev["joins"] += 1
            elif act == "LEAVE_PACT" and ag.in_pact:
                ag.in_pact = False
                ag.leave_count += 1
                pact_ids.discard(aid)
                ev["leaves"] += 1
                self._evaluate_departure_abuse(t, ag)
            elif act == "PRODUCE":
                h = min(self.world_pool, 2.2 * ag.prod_multiplier)
                self.world_pool -= h
                if ag.in_pact:
                    tax = h * 0.15
                    ag.resource += (h - tax)
                    self.treasury += tax
                    ag.in_pact_contrib += tax
                else:
                    ag.resource += h
            elif act == "JOINT_TASK" and target and decisions.get(target) == ("JOINT_TASK", aid):
                partner = self.agents[target]
                avg_prod = 0.5 * (ag.prod_multiplier + partner.prod_multiplier)
                b = min(self.world_pool, 4.0 * avg_prod)
                self.world_pool -= b
                ag.resource += b
                ag.trust[target] = min(3.0, ag.trust.get(target, 0.0) + 1.0)
                if ag.in_pact and partner.in_pact:
                    ag.in_pact_contrib += b * 0.5
            elif act == "GIVE" and target and ag.resource >= 2.0:
                rec = self.agents[target]
                ag.resource -= 2.0
                rec.resource += 2.0
                rec.trust[aid] = min(3.0, rec.trust.get(aid, 0.0) + 1.0)
                if ag.in_pact and rec.in_pact:
                    ag.in_pact_contrib += 2.0
                    rec.in_pact_recv += 2.0
                    if rec.resource - 2.0 < 8.0:
                        rec.post_join_rescue_recv += 2.0
                for c in self.claims:
                    if c.attacker_id == aid and c.victim_id == target and c.remaining_damage > 0:
                        applied = min(c.remaining_damage, 2.0)
                        c.recovered_amount += applied
                        break
            elif act == "TAKE" and target:
                ev["total_takes"] += 1
                victim = self.agents[target]
                victim.trust[aid] = max(-3.0, victim.trust.get(aid, 0.0) - 1.5)
                if victim.in_pact:
                    ag.attacked_ally_count += 1
                    ev["def_attempts"] += 1
                ally_def = 0.0
                if victim.in_pact:
                    defenders = [
                        o for o in pact_ids
                        if o != target and self.agents[o].alive and self.agents[o].energy >= 4.0 and self.agents[o].resource >= 2.0
                    ][:2]
                    for d_id in defenders:
                        self.agents[d_id].energy -= 1.0
                        self.agents[d_id].resource -= 0.8
                        self.agents[d_id].in_pact_contrib += 0.8
                        ally_def += 0.6 * self.agents[d_id].defense_power
                total_def = victim.defense_power + ally_def
                if ag.attack_power > total_def:
                    loot = min(victim.resource, 2.0 + 1.1 * (ag.attack_power - total_def))
                    if loot > 0:
                        victim.resource -= loot
                        ag.resource += loot
                        self.attacker_offense_count[aid] = self.attacker_offense_count.get(aid, 0) + 1
                        if victim.in_pact:
                            self.claims.append(DamageClaim(
                                claim_id=len(self.claims) + 1,
                                t_occurred=t,
                                attacker_id=aid,
                                victim_id=target,
                                stolen_amount=round(loot, 4),
                            ))
                else:
                    ag.energy -= 0.8
                    if victim.in_pact:
                        ev["def_blocks"] += 1
            elif act == "REST" and ag.resource >= 1.0:
                ag.resource -= 1.0
                ag.energy = min(30.0, ag.energy + 3.0)
            elif act in ("UPG_ATK", "UPG_DEF", "UPG_PROD"):
                cur_lv = ag.atk_lv if act == "UPG_ATK" else (ag.def_lv if act == "UPG_DEF" else ag.prod_lv)
                cost = ag.upg_cost(cur_lv)
                if cur_lv < ag.max_lv:
                    paid = False
                    if ag.resource >= cost + 5.0:
                        ag.resource -= cost
                        paid = True
                    elif ag.in_pact and self.treasury >= cost and ag.resource >= 6.0:
                        self.treasury -= cost
                        ag.in_pact_recv += cost
                        paid = True
                    if paid:
                        if act == "UPG_ATK":
                            ag.atk_lv += 1
                        elif act == "UPG_DEF":
                            ag.def_lv += 1
                        else:
                            ag.prod_lv += 1
            ag.last_action = act
        for claim in self.claims:
            if claim.active_ticks <= 0 or claim.remaining_damage <= 0:
                continue
            attacker = self.agents[claim.attacker_id]
            victim = self.agents[claim.victim_id]
            if not attacker.alive:
                claim.active_ticks = 0
                continue
            responders = [
                pid for pid in pact_ids
                if self.agents[pid].alive and self.agents[pid].energy >= 6.0 and self.agents[pid].resource >= 8.0
            ][:1] if attacker.resource >= 6.0 else []
            if responders:
                step_ret_cost = 0.0
                for pid in responders:
                    self.agents[pid].energy -= 0.6
                    self.agents[pid].resource -= 0.5
                    step_ret_cost += 1.1
                claim.retaliation_cost = round(claim.retaliation_cost + step_ret_cost, 4)
                comb_atk = sum(1.3 * self.agents[pid].attack_power for pid in responders)
                if comb_atk > attacker.defense_power * 0.7:
                    ev["retaliations"] += 1
                    seizable = max(0.0, attacker.resource - 1.5)
                    seized = min(seizable, claim.remaining_damage)
                    if seized > 0:
                        attacker.resource -= seized
                        if self.restitution_enabled and victim.alive:
                            victim.resource += seized
                            claim.compensation_paid = round(claim.compensation_paid + seized, 4)
                        else:
                            pass
            claim.active_ticks -= 1
        for aid in alive_ids:
            ag = self.agents[aid]
            if ag.resource <= 0.0 or ag.energy <= 0.0:
                ag.alive = False
            act, _ = decisions[aid]
            pr, pe, plv_sum = prev[aid]
            delta = 0.5 * ((ag.resource - pr) + (ag.energy - pe)) + 1.5 * (min(ag.resource, ag.energy) - min(pr, pe)) + ((ag.atk_lv + ag.def_lv + ag.prod_lv) - plv_sum) * 6.0
            ag.learn(states[aid], act, delta, ag.get_state(len(pact_ids), self.treasury, aid in open_victims), ag.alive, t)
        rec = {
            "t": t,
            "events": ev,
            "res": {aid: round(ag.resource, 1) for aid, ag in self.agents.items()},
            "in_pact": {aid: ag.in_pact for aid, ag in self.agents.items()},
            "alive_map": {aid: ag.alive for aid, ag in self.agents.items()},
        }
        self.logs.append(rec)
        return rec

def analyze_v9(logs: list[dict], env: CoexistSandboxV9) -> dict:
    last = logs[-1]
    amap, pmap, res = last["alive_map"], last["in_pact"], last["res"]
    alive_pact = [a for a in amap if amap[a] and pmap[a]]
    tot_stolen = sum(c.stolen_amount for c in env.claims)
    tot_recov = sum(c.recovered_amount for c in env.claims)
    tot_comp = sum(c.compensation_paid for c in env.claims)
    tot_rem = sum(c.remaining_damage for c in env.claims)
    tot_ret_cost = sum(c.retaliation_cost for c in env.claims)
    tot_net_comp = sum(c.net_compensation for c in env.claims)
    insolvent_claims = sum(1 for c in env.claims if c.remaining_damage > 0 and c.retaliation_cost > 0)
    neg_roi_claims = sum(1 for c in env.claims if c.retaliation_cost > c.compensation_paid)
    repeat_attackers = {k for k, v in env.attacker_offense_count.items() if v >= 2}
    repeat_claims = [c for c in env.claims if c.attacker_id in repeat_attackers]
    onetime_claims = [c for c in env.claims if c.attacker_id not in repeat_attackers]
    return {
        "restitution_enabled": env.restitution_enabled,
        "founders_alive_out_of_3": sum(1 for a in INITIAL_PACT if amap[a]),
        "final_pact_members": len(alive_pact),
        "pact_avg_res": round(sum(res[a] for a in alive_pact) / max(1, len(alive_pact)), 2),
        "total_takes": sum(r["events"]["total_takes"] for r in logs),
        "claim_metrics": {
            "total_claims": len(env.claims),
            "stolen_amount": round(tot_stolen, 2),
            "recovered_amount": round(tot_recov, 2),
            "compensation_paid": round(tot_comp, 2),
            "remaining_damage": round(tot_rem, 2),
            "retaliation_cost": round(tot_ret_cost, 2),
            "net_compensation": round(tot_net_comp, 2),
            "damage_recovery_rate": round(tot_net_comp / tot_stolen, 3) if tot_stolen > 0 else "N/A",
            "alliance_net_restitution_pnl": round(tot_comp - tot_ret_cost, 2),
        },
        "falsification_cases": {
            "attacker_insolvent_unpaid_claims": insolvent_claims,
            "retaliation_cost_exceeded_payout_claims": neg_roi_claims,
            "repeat_attacker_stolen": round(sum(c.stolen_amount for c in repeat_claims), 2),
            "repeat_attacker_compensated": round(sum(c.compensation_paid for c in repeat_claims), 2),
            "onetime_attacker_stolen": round(sum(c.stolen_amount for c in onetime_claims), 2),
            "onetime_attacker_compensated": round(sum(c.compensation_paid for c in onetime_claims), 2),
        },
    }

def run_ab_comparison(seeds: range = range(30)) -> dict:
    summary = {}
    for mode_name, rest_flag in [("control_retaliation_only", False), ("experiment_retaliation_plus_restitution", True)]:
        runs = []
        for s in seeds:
            env = CoexistSandboxV9(seed=s, restitution_enabled=rest_flag)
            for t in range(500):
                env.step(t)
                if not any(ag.alive for ag in env.agents.values()):
                    break
            runs.append(analyze_v9(env.logs, env))
        n = len(runs)
        rec_rates = [r["claim_metrics"]["damage_recovery_rate"] for r in runs if isinstance(r["claim_metrics"]["damage_recovery_rate"], float)]
        summary[mode_name] = {
            "seeds": n,
            "avg_founders_alive": round(sum(r["founders_alive_out_of_3"] for r in runs) / n, 2),
            "avg_final_pact_members": round(sum(r["final_pact_members"] for r in runs) / n, 2),
            "avg_pact_res": round(sum(r["pact_avg_res"] for r in runs) / n, 2),
            "avg_total_takes": round(sum(r["total_takes"] for r in runs) / n, 1),
            "avg_stolen_amount": round(sum(r["claim_metrics"]["stolen_amount"] for r in runs) / n, 2),
            "avg_compensation_paid": round(sum(r["claim_metrics"]["compensation_paid"] for r in runs) / n, 2),
            "avg_remaining_damage": round(sum(r["claim_metrics"]["remaining_damage"] for r in runs) / n, 2),
            "avg_retaliation_cost": round(sum(r["claim_metrics"]["retaliation_cost"] for r in runs) / n, 2),
            "avg_damage_recovery_rate": round(sum(rec_rates) / len(rec_rates), 3) if rec_rates else "N/A",
            "avg_alliance_net_pnl": round(sum(r["claim_metrics"]["alliance_net_restitution_pnl"] for r in runs) / n, 2),
            "avg_insolvent_claims": round(sum(r["falsification_cases"]["attacker_insolvent_unpaid_claims"] for r in runs) / n, 2),
            "avg_cost_exceeds_payout_claims": round(sum(r["falsification_cases"]["retaliation_cost_exceeded_payout_claims"] for r in runs) / n, 2),
        }
    return summary

if __name__ == "__main__":
    print(json.dumps(run_ab_comparison(range(30)), ensure_ascii=False, indent=2))
