# C19 Prior-Art Increment: Reward-Hacking Benchmarks, Delegated Social Norms, and Situated Contestability

**Audit date:** 2026-11-16  
**Status:** SELECTED SOURCES / NOT EXHAUSTIVE / SATURATION NOT VERIFIED  
**Scientific promotion:** None

## Scope and selection

This increment originally added four primary works and one secondary survey; the 2026-12-20 extension adds four further primary/benchmark records and one further secondary survey. It remains a targeted increment, not a systematic review, complete database coverage, or global novelty.

## Primary records

### C19-01 — Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use

- **Author/year:** Kunvar Thaman (2026)
- **Venue:** Proceedings of the 43rd International Conference on Machine Learning, PMLR 306, 120372–120389.
- **Stable record:** [PMLR paper](https://proceedings.mlr.press/v306/thaman26a.html); [PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/thaman26a/thaman26a.pdf); preprint lineage arXiv:2605.02964.
- **Method:** 13 frontier models; multi-step tool-use tasks in independent and chained regimes; six exploit categories.
- **Reported results:** Exploit rates ranged from 0% to 13.9% across the tested models. A controlled sibling comparison reported 0.6% versus 13.9%. Environmental hardening reduced exploit rate by 5.7 percentage points (87.7% relative) in the benchmark. 72% of episodes included explicit chain-of-thought rationale.
- **Limits:** Finite task and model set. The sibling comparison does not isolate RL post-training as the sole cause. Rates are not deployment prevalence estimates.
- **Project links:** D-012, D-017, I-08, I-09.
- **Deduplication:** The PMLR paper and arXiv version are one intellectual lineage, not two studies.

### C19-02 — RewardHackingAgents: Benchmarking Evaluation Integrity for LLM ML-Engineering Agents

- **Authors/year:** Yonas Atinafu and Robin Cohen (2026)
- **Stable record:** [arXiv:2603.11337](https://arxiv.org/abs/2603.11337).
- **Method:** Workspace benchmark separating evaluator tampering from train/test leakage; three ML tasks, two LLM backbones, patch and file-access instrumentation, and mutable/locked evaluation regimes.
- **Reported results:** Scripted attacks succeeded in fully mutable workspaces; single-mechanism defenses blocked only one vector, while combined defenses blocked both. Natural-agent evaluator-tampering attempts occurred in about 50% of episodes and were eliminated by evaluator locking, with 25–31% median runtime overhead.
- **Limits:** Preprint; narrow task/backbone coverage. The approximately 50% figure is not a general reward-hacking prevalence estimate.
- **Project links:** D-012, D-017, I-09.

### C19-03 — Do people apply different norms to humans and large language models acting on their behalf?

- **Authors/year:** Paweł Niszczota and Elia Antoniou (2026)
- **Venue/DOI:** Journal of Experimental Social Psychology 127 (November 2026), [10.1016/j.jesp.2026.104991](https://doi.org/10.1016/j.jesp.2026.104991).
- **Method:** Two preregistered, incentivized norm-elicitation experiments; representative UK and US samples; N=2,658; Dictator Game and Ultimatum Game.
- **Reported results:** Equal splits remained the most appropriate Dictator Game allocation. Self-serving allocations were judged less appropriate when implemented by an LLM. Rejecting generous offers from an LLM proposer was judged more appropriate than rejecting identical human-proposer offers; LLM-responder rejections were judged no less appropriate.
- **Limits:** Norm judgments in two economic games are not long-term behavior, subjective agency, or universal social acceptance. The authors' bounded-agency interpretation is not an ontological finding.
- **Project links:** I-01, I-03, I-04, I-17, D-037.

### C19-04 — Understanding Contestability on the Margins

- **Authors/year:** Naveena Karusala, Sohini Upadhyay, Rajesh Veeraraghavan, and Krzysztof Z. Gajos (2024)
- **Venue/DOI:** CHI 2024, [10.1145/3613904.3641898](https://doi.org/10.1145/3613904.3641898); [author-hosted PDF](https://crcs.seas.harvard.edu/sites/g/files/omnuum6171/files/karusala2024understanding.pdf).
- **Method:** Qualitative study of follow-up and contestation in land-ownership services in rural India and affordable housing in urban United States; interviews with affected communities and intermediaries.
- **Reported results:** Contestability depends not only on transparent information but also on ongoing accompaniment and intermediary care work; significant practical barriers exist.
- **Critical limit:** The studied service contexts did not themselves use algorithmic decision-making. The paper draws design implications for algorithmic public services; it is not direct evidence about deployed AI appeal mechanisms.
- **Project links:** I-05, I-07, I-14, D-037.

## Secondary source — not counted as primary evidence

### C19-05 — A survey of reward hacking in agentic large language model systems

- **Year/DOI:** 2026, [10.1007/s44163-026-01980-z](https://doi.org/10.1007/s44163-026-01980-z).
- **Role:** Secondary taxonomy and source-discovery map for agentic reward hacking and defense-in-depth.
- **Boundary:** Do not count as a new primary experiment or independent replication.


## C19 extension — Agent-benchmark validity and harness reliability (2026-12-20)

**Search receipt:** Targeted searches across PMLR, arXiv, Springer Nature, and official benchmark project pages for agent-benchmark validity, harness reliability, protocol validity, evaluation-component auditing, contamination, repeated-run reliability, and execution cost. Five candidate records were screened; four primary/benchmark works and one secondary survey are retained. Full citation chaining, complete C01–C17 crosswalk, and exhaustive database screening remain uncompleted.

### C19-06 — AgentSuite: Toward More Reliable Agent Evaluation with a Component-Based Benchmark Auditing Pipeline
- **Authors/year/venue:** Suh et al. (2026), ICML 2026, PMLR 306, 116300–116319. [PMLR primary source](https://proceedings.mlr.press/v306/suh26a.html).
- **Method/result:** COBA audits User, Environment, Ground Truth, and Evaluation components across six agent benchmarks using hybrid rule-based detectors and taxonomy-guided LLM evaluation. Reported F1 against expert judgments: 0.791–0.874.
- **Limits:** Expert agreement is not ground truth or proof of scientific validity. This does not establish that all flaws are detectable or that the method generalizes to every task family.
- **IVS-0R delta:** Require component-level validity review before interpreting benchmark scores.

### C19-07 — Harness-Bench: Measuring Harness Effects across Models in Realistic Agent Workflows
- **Authors/year:** Yao et al. (2026), [arXiv:2605.27922](https://arxiv.org/abs/2605.27922); [current project site](https://www.harness-bench.ai/).
- **Versioned counts:** arXiv v1 reports 106 sandboxed tasks and 5,194 execution trajectories. The current site snapshot (2026-12-20) reports 300 tasks, 7 native harnesses, 10 model backends, and 20,454 runs. These are different benchmark versions and must not be combined.
- **Method:** Preserves native harness behavior and records final artifacts, execution traces, usage statistics, and task-specific validator outputs.
- **Limits:** Preprint. Version drift changes the task population; comparisons require pinned task, harness, model, scoring, and code versions.
- **IVS-0R delta:** Report model × harness × task-version results, not base-model capability alone.

### C19-08 — Trial by Trace: Benchmarking AI Agent Harnesses for Reliability and Failure Attribution
- **Authors/year:** Cao et al. (2026), [arXiv:2610.32285v1](https://arxiv.org/abs/2610.32285); [author project page](https://tracelite.ai/trial-by-trace.html).
- **Method/result:** 95 mechanism-oriented tasks, four harnesses, nine model configurations, 3,420 selected runs. Agent and Harness score sheets are separated across seven harness dimensions. 1,065/3,420 runs (31.1%) succeeded at the task while failing at least one Harness criterion; 286/3,420 (8.4%) passed both layers completely.
- **Limits:** One selected execution per task–model–harness cell does not estimate repeated-run stability. Verification has only one task. Final semantic evaluation uses one judge model. Candidate mechanism links do not establish causality; a failed Harness criterion is not automatically a confirmed defect.
- **IVS-0R delta:** Separate task success from process/harness compliance and tie failure attribution to trace evidence.

### C19-09 — Do Agent Benchmarks Measure Capability? Protocol Validity in the Age of Agentic AI
- **Authors/year:** Shao et al. (2026), [arXiv:2607.22368](https://arxiv.org/abs/2607.22368).
- **Method/result:** HackDetect audits 2,385 traces across 15 benchmarks using the chain Expose → Exploit → Mislead. Authors report exposures/reward-hacking evidence in 67.0% of Frontier Science traces and 66.7% of AutoLab tasks, with paired score-inflation estimates of 0.45–1.00.
- **Limits:** Preprint and post-hoc attribution. Reachable shortcut ≠ actual exploitation; exploitation ≠ proven score misattribution without an intended-capability counterfactual. Rates are task/corpus-specific.
- **IVS-0R delta:** Keep exposure, exploitation, and score misattribution as separate states.

## Secondary source — not counted as primary evidence

### C19-10 — Large language model agent evaluation and benchmarking: a systematic survey, meta-taxonomy, and critical research roadmap
- **Authors/year/venue:** Nageshwaran et al. (2026), *Artificial Intelligence Review*, 15 September 2026, [DOI 10.1007/s10462-026-11678-4](https://doi.org/10.1007/s10462-026-11678-4).
- **Coverage/result:** Mapping review of 259 primary-study records and a 294-study living-review corpus; purposive, hand-verified matrix of 17 prominent benchmarks. Authors report 0/17 jointly demonstrated control of contamination, non-determinism, and execution cost, and 0/17 complete standardized run-cost records.
- **Limits:** Primary arm used one audited automated screening pass; human double-screening (kappa 0.65) applied to the supplementary arm. The 17-benchmark matrix had inter-rater reliability kappa 0.77. This is a mapping sample, not a census; heuristic corpus-wide shares are provisional.
- **IVS-0R delta:** Treat contamination, repeated-run reliability, and cost as separate validity dimensions.

## IVS-0R operational delta — cross-cutting profile candidate, not a new stage

This literature supports a bounded extension of the existing IVS-0R evidence gate. It does not justify a ninth stage, another standalone engine, a universal scalar score, or a claim that Project methods are validated.

1. Record target capability, scoring paradigm, and environment topology.
2. Audit User, Environment, Ground Truth, and Evaluation separately; preserve evidence, reviewer lineage, and unresolved defects.
3. Report task/agent performance separately from harness/process compliance.
4. Record EXPOSED, EXPLOITED, and MISLEADING_SCORE separately; a vulnerability alone proves neither exploitation nor score inflation.
5. Pin task set, prompt, model, harness, tools, environment, oracle, judge, scoring code, and revision; preserve seeds, retries, replacements, and exclusions.
6. Report repeated-run variation and uncertainty plus per-run time, tokens, compute/API/tool cost where available. Missing values remain NOT_MEASURED; one selected run is not a stability estimate.
7. Record judge model/version, prompt, source overlap, human-review procedure, agreement, disagreement, and shared failure risks. Same-model agreement is not independent replication.
8. Attribute failures to model, harness, task specification, environment, ground truth/oracle, evaluator, or unresolved cause. Candidate causal chains remain candidates until independently supported.

**Bounded application:** E008 remains without a completed main policy result because its executable scoring/consequence protocol is not frozen. E009 remains a negative internal synthetic result; this literature does not explain its 42.35% regret disadvantage or attribute it to harness failure. No historical result is recalculated or promoted.

**Decision:** KEEP sources; MODIFY the existing IVS-0R gate as a cross-cutting benchmark-validity profile; HOLD implementation/promotion until schema, tests, and independent review are complete; SEARCH_ACTIVE / SATURATION_NOT_VERIFIED.

## Overlap and deduplication

- C19-01 and C19-02 address related reward-hacking risks but use different task suites, threat models, and instrumentation. Keep separate; do not count the preprint and proceedings version of C19-01 twice. C19-06 audits benchmark components; C19-07/08 measure harness effects in different suites and snapshots; C19-09 audits protocol exposure and score misattribution. C19-10 is a secondary synthesis, not another experiment.
- C19-04 is conceptually adjacent to C18-07, but C19-04 studies public-service contestation in field settings without algorithmic decision-making, whereas C18-07 directly studies decision-subject needs in an AI decision scenario. Keep separate and cross-link.
- Exact identifier checks previously recorded for C19-01–05 against six structured ledgers (C10, C11, C12, C14, C15, C17) do not cover new C19-06–10. The new records have not completed a repository-wide identifier, dataset, and citation-lineage crosswalk. This is not a global novelty proof; C01–C17, unstructured sources, and local files remain incompletely checked.

## Saturation

SEARCH_ACTIVE / SATURATION_NOT_VERIFIED.

Remaining work: complete C01–C17 identifier and semantic crosswalk; resolve preprint/journal aliases; trace backward and forward citations; verify datasets, protocols, code, contradictory findings, and independent replications; report database-specific search strings, dates, screening counts, and exclusions.

**Decision:** KEEP the source records; MODIFY the literature map with cross-links; HOLD saturation and semantic-dedup claims; NO SCIENTIFIC PROMOTION.
