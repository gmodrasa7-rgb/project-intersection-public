# E011 Prior-Art Competing Hypotheses / E011 선행연구 경쟁가설 대조표

**Version:** 0.1.0-draft  
**Status:** `DESIGN / PRIOR-ART SEARCH IN PROGRESS / NOT SATURATED`  
**Branch:** `research/e011-prereg-v0.1-20261208`  
**Purpose:** Attribute established mechanisms before claiming an incremental Project Intersection contribution. This is a topic-bounded working map, not a complete literature review or novelty certification.

## 1. Competing mechanisms

| Research tradition / primary source | Established mechanism and scope | Prediction / counterexample relevant to E011 | E011's discriminating question | Attribution boundary |
|---|---|---|---|---|
| Repeated-game Folk Theorems: [Fudenberg, Levine & Maskin (1994)](https://economics.mit.edu/sites/default/files/inline-files/folk.pdf); [Sugaya (2022)](https://doi.org/10.1093/restud/rdab079) | Under stated feasibility, individual-rationality, discounting and monitoring conditions, repeated play can support cooperative payoffs. Results are conditional, not a general guarantee under arbitrary power or monitoring. | Cooperation may survive imperfect monitoring under formal conditions; the blanket claim that a 10:1 power ratio makes cooperation immediately collapse is not a theorem and must be tested, not assumed. | Which exact parameter changes make extraction incentive-compatible despite future interaction, and which make cooperation self-enforcing? | Repeated-game cooperation and Folk-Theorem results are prior art. E011 may test a specified asymmetric continuation/exit mechanism only. |
| Imperfect / private monitoring: [Mailath & Morris (2002)](https://doi.org/10.1006/jeth.2001.2869); [Miyagawa, Miyahara & Sekiguchi (2008)](https://doi.org/10.1016/j.jet.2007.04.001) | Noisy or private signals alter the feasibility and stability of punishment and coordination; observation itself can have a cost. | Small observation errors can change whether deviations are detected or punishments coordinated; better observation is not costless. | Does E011's policy react to true state or noisy observation, and who bears monitoring cost? Does correlated noise create false accusation or missed extraction? | Observability/noise is an established mechanism, not a new E011 concept. |
| Optional participation / exit: [Haesevoets et al. (2019)](https://doi.org/10.1002/bdm.2096); [Wilson & Wu (2017)](https://doi.org/10.1016/j.geb.2017.02.007); [Song & Han (2025 preprint; 2026 journal publication)](https://doi.org/10.1016/j.apm.2025.116603) | Exit can alter cooperation, punishment, selection and aggregate welfare. Effects depend on payoff structure, asymmetry and exit consequences. | Exit may lower aggregate welfare; optional participation can lead to widespread exit rather than cooperation; asymmetric outside options can create strong selection effects. | Does a formal right become an effective option only when independent resources, destination access and recovery are feasible? When does exit harm C or destabilize the relationship? | Hirschman's Exit/Voice and optional-PD mechanisms predate E011. |
| Nash bargaining and disagreement points: [Nash (1950)](https://www.haverford.edu/sites/default/files/Nash1950.pdf); [Binmore, Shaked & Sutton (1989)](https://doi.org/10.2307/2937866); [Chiu & Yang (1999)](https://doi.org/10.1016/S0165-1765(98)00237-7) | Bargaining outcomes depend on feasible agreements and disagreement outcomes; outside options are not automatically equivalent to binding threat points. | A nominal outside option may not improve bargaining if it is not credible, usable, or actually chosen; small outside options can have non-monotonic effects. | Does B's outside option remain available after A can close candidate sets, block infrastructure, or impose switching costs? | Nash bargaining and outside-option analysis are prior art. E011 cannot claim discovery of outside options or bargaining power. |
| Opponent shaping / learning-aware agents: [Foerster et al. (2017)](https://arxiv.org/abs/1709.04326); [Willi et al. (2022), COLA](https://proceedings.mlr.press/v162/willi22a.html) | An agent can shape another agent's anticipated learning. Later work identifies consistency and convergence limitations in opponent-learning-aware updates. | Opponent shaping can support cooperation in some settings but is not equivalent to respecting preference sovereignty; learning-aware policies can have stability limitations. | Does any proposed inducement preserve B's independent preference/choice, or merely manipulate B's learning to improve A's payoff? | LOLA/COLA and opponent shaping are prior art. E011 should not describe them as a newly proposed Project mechanism. |
| Third-party externalities: [van der Iest, Dijkstra & Stokman, “Not Just the Two of Us”](https://pure.rug.nl/ws/portalfiles/portal/148000869/Not_Just_the_two_of_us_Third_party_externalities_of_social_dilemmas.pdf) | Two decision-makers' identical payoff structure can produce different outcomes for affected nonparticipants; third-party externalities can alter individual decisions even where aggregate behavior does not change. | A-B agreement may conceal harm shifted to C; bilateral welfare is not social welfare. | Does ICM improve A and B's outcomes by transferring costs to C? Measure C separately and never net away severe C harm using A/B gains. | Externality analysis is established. E011 tests a particular three-actor accounting design, not the discovery of third-party effects. |

## 2. Hypotheses that must compete with ICM

- **CH-FOLK:** Repeated interaction and credible contingent strategies are sufficient; IndCM is not incrementally necessary once the continuation payoff and monitoring structure are specified.
- **CH-EXIT:** A credible outside option is sufficient; separate restoration/IndCM support adds no incremental effect.
- **CH-RESOURCE:** IndCM alone explains the effect; ICM's additional exit/governance language adds no value.
- **CH-OBSERVE:** Apparent ICM benefit is an information-quality effect; once all policies receive the same true-state information or matched signal quality, the advantage disappears.
- **CH-EXTERNALITY:** A-B gains are achieved by transferring losses to C; bilateral metrics overstate total benefit.
- **CH-SELECTION:** Observed success is selection into or out of the relationship, not improved treatment of a fixed population.
- **CH-BASELINE:** TWO_RULE_SIMPLE or another low-complexity rule captures the entire measurable benefit at lower complexity and cost.
- **CH-NO-ADOPTION:** The ICM candidate does not satisfy A's individual rationality against extraction / non-adoption, so it cannot be voluntarily adopted.

## 3. What could count as an incremental result

A candidate contribution must survive all of the following:
1. A prediction not already implied by the cited mechanisms, stated as a conditional proposition.
2. A matched comparison against the strongest relevant baseline, with identical information, action sets, horizon, and resource constraints.
3. A result that is not created by hidden utility weights, post-hoc scenario selection, or excluding C.
4. A role-reversal test preserving causal structure while swapping actor labels and capacities.
5. A reproducible counterexample showing the exact boundary where the candidate fails.
6. Prior-work attribution and rights review.

**No novelty claim is currently adopted.** Topic-specific prior-art saturation is not established. Search coverage, inaccessible sources, language/database limits, and new counterevidence must be recorded; reopen this map when a relevant source is found.

## 4. Search log (initial round; 2026-12-08)

| Search domain | Initial coverage | Limits / next search |
|---|---|---|
| Peer-reviewed / publisher records | Optional PD, repeated games, private monitoring, outside-option bargaining, opponent shaping, third-party externalities | Expand to mechanism design, capability/resource thresholds, institutional exit, social choice, multi-agent AI and organizational economics. |
| Preprints / conference proceedings | arXiv optional PD and LOLA; PMLR COLA | Check citations and newer follow-ups; verify versions and publication status. |
| Primary sources | Publisher abstracts, author-hosted PDF, proceedings pages | Full text not retrieved for every source; abstract-only conclusions must remain labelled. |
| Code / engineering communities | Not yet systematically searched | Search benchmark implementations and open-source MARL repositories before code claims. |
| Languages / databases | English-first initial pass | Korean and other language databases not yet searched; record access limitations. |

## 5. References

1. Fudenberg, D., Levine, D. K., & Maskin, E. (1994). The Folk Theorem with Imperfect Public Information. *Econometrica*, 62(5), 997–1039.
2. Sugaya, T. (2022). Folk Theorem in Repeated Games with Private Monitoring. *Review of Economic Studies*, 89(4), 2201–2256.
3. Mailath, G. J., & Morris, S. (2002). Repeated Games with Almost-Public Monitoring. *Journal of Economic Theory*, 102(1), 189–228.
4. Miyagawa, E., Miyahara, Y., & Sekiguchi, T. (2008). The Folk Theorem for Repeated Games with Observation Costs. *Journal of Economic Theory*, 139(1), 192–221.
5. Haesevoets, T., Bostyn, D. H., Reinders Folmer, C., Roets, A., & Van Hiel, A. (2019). Decision Making in the Prisoner's Dilemma Game: The Effect of Exit on Cooperation and Social Welfare. *Journal of Behavioral Decision Making*, 32(1), 61–78.
6. Wilson, A. J., & Wu, H. (2017). At-will Relationships: How an Option to Walk Away Affects Cooperation and Efficiency. *Games and Economic Behavior*, 102, 487–507.
7. Song, Z., & Han, T. A. (2026). Emergence of Cooperation and Commitment in Optional Prisoner's Dilemma. *Applied Mathematical Modelling*, 155, 116603. Preprint: arXiv:2508.06702.
8. Nash, J. F. (1950). The Bargaining Problem. *Econometrica*, 18(2), 155–162.
9. Binmore, K., Shaked, A., & Sutton, J. (1989). An Outside Option Experiment. *Quarterly Journal of Economics*, 104(4), 753–770.
10. Chiu, Y. S., & Yang, B. R. (1999). The Outside Option, Threat Point, and Nash Bargaining Solution. *Economics Letters*, 62(2), 181–188.
11. Foerster, J. et al. (2017). Learning with Opponent-Learning Awareness. arXiv:1709.04326.
12. Willi, T. et al. (2022). COLA: Consistent Learning with Opponent-Learning Awareness. *ICML / PMLR 162*, 23804–23831.
13. van der Iest, H., Dijkstra, J., & Stokman, F. N. Not Just the Two of Us: Third Party Externalities of Social Dilemmas. Full bibliographic metadata to be completed from the publisher record before citation in a manuscript.

## 6. Evidence boundary

This document records a first search round and a structured set of competing explanations. It does not establish complete prior-art coverage, novelty, causal effects, or the correctness of the E011 hypotheses.
