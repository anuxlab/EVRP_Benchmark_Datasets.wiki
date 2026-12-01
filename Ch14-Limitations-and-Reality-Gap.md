# Ch14 · Limitations and the Reality Gap

⬅️ [Ch13](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch13-Experimental-Results) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch15](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch15-Ingestion-Framework-and-Roadmap)

An honest knowledge base states what has *not* been achieved. This chapter lists technical and scientific limits and compares the lab with real deployments.

![Maturity scorecard](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-reality-scorecard.png)
*Figure 14.1 — Author self-assessment of maturity on a 0–5 scale (judgement, not a measurement).*

## Scientific and technical limits

| Area | Limitation | Consequence |
|---|---|---|
| Heterogeneity | formats, units and objectives vary across datasets | universal parsing ≠ universal semantics ([Ch03](Ch03-EVRP-Variants-and-Taxonomy)) |
| Licensing | public access ≠ redistribution right | 7 of 13 catalogue-only sets need manual review ([Ch06](Ch06-Benchmark-Landscape)) |
| Parser coverage | only two formats implemented | unknown encodings/fields escape validation |
| Mathematical validity | structural checks only | no feasibility or optimality evidence ([Ch07](Ch07-Data-Formats-and-Parsers)) |
| Comparability | objectives, tolerances, seeds, hardware must be aligned | no leaderboard yet |
| Runner constraints | 4 vCPU/16 GB/6 h [[102]](https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners: supported runners and hardware resources") [[103]](https://docs.github.com/en/actions/reference/usage-limits-billing-and-administration "Actions usage limits, billing and administration (job time limit, artifact retention)") | no HPC-scale experiments |
| API fragility | Mendeley/other endpoints change | adapter needs live testing ([Ch13](Ch13-Experimental-Results)) |
| Static inputs | dispatch lists are authored in YAML | manual maintenance per new dataset |
| Archival | artifact retention (90 days default) [[103]](https://docs.github.com/en/actions/reference/usage-limits-billing-and-administration "Actions usage limits, billing and administration (job time limit, artifact retention)") | need DOI/release-backed archives |

## Feasibility vs structure — a precise statement

Let $\mathcal I$ be an instance. Define predicates $\mathrm{Parse}(\mathcal I)$, $\mathrm{Struct}(\mathcal I)$, $\mathrm{Sem}(\mathcal I)$ (necessary semantic conditions such as reachability), $\mathrm{Feas}(\mathcal I)$ ("a feasible solution exists") and $\mathrm{Opt}$ ("a given solution is optimal"):

$$
\mathrm{Opt}\ \Rightarrow\ \mathrm{Feas}\ \Rightarrow\ \mathrm{Sem}\ \Rightarrow\ \mathrm{Struct}\ \Rightarrow\ \mathrm{Parse},
$$

and **none of the reverse implications holds**. The lab currently establishes only the last two links. Each reverse step requires new evidence: semantic checks, a solver or feasibility procedure, a proof or bound. Reporting "109/109 passed" is a claim about $\mathrm{Struct}$ only.

## How close is the simulation to reality?

| Dimension | Real-world EV logistics | The lab |
|---|---|---|
| Scale | thousands of vehicles; Amazon reports 40,000+ Rivian vans [[95]](https://www.supplychain247.com/article/amazon-rivian-electric-delivery-van-fleet-40000/transportation "Amazon's Rivian electric delivery van fleet tops 40,000") | 109 small benchmark files |
| Data | live telematics, traffic, charger status, prices | static academic instances |
| Objective | cost, service level, emissions, driver rules | distance/structure validation |
| Learning from drivers | real routes encode implicit knowledge; drivers' tours were ~12.9 % longer than optimal on the Amazon dataset but still reflect constraints [[98]](https://arxiv.org/abs/2112.15192 "Constrained local search for last-mile routing (arXiv:2112.15192)") | none |
| Operations | dispatch, re-planning, charger queues | none |
| Governance | model risk, approvals, audit | licence gates and PR review (**analogous**) |

**Where the lab is genuinely analogous:** data-pipeline discipline — staged ingestion, hashing, gates, reviewed promotion. **Where it is not:** operations research at scale, real-time decisions, and monetary outcomes.

## Questions and answers

<details><summary><b>Q1. Is a free-runner simulation "useful" at all?</b></summary>

For the *data lifecycle* — yes: it exercises acquisition, validation and governance in a reproducible way. For algorithmic or operational conclusions — no; that requires different infrastructure.
</details>

<details><summary><b>Q2. What is the single most important next step?</b></summary>

Close the acquisition loop: run one acquisition per dataset, inspect logs and artifacts, resolve licences, and merge eligible data only via reviewed PRs ([Ch15](Ch15-Ingestion-Framework-and-Roadmap)).
</details>

<details><summary><b>Q3. Why is the scorecard subjective?</b></summary>

Maturity is a judgement against the acceptance gates; the axes and values are stated so readers can disagree explicitly.
</details>

<details><summary><b>Q4. Could the runners host solver benchmarks?</b></summary>

Small, time-limited smoke benchmarks, yes; publishable comparisons require controlled hardware, recorded seeds, solver versions and feasibility checkers.
</details>

## Further reading

[[103]](https://docs.github.com/en/actions/reference/usage-limits-billing-and-administration "Actions usage limits, billing and administration (job time limit, artifact retention)") · [[98]](https://arxiv.org/abs/2112.15192 "Constrained local search for last-mile routing (arXiv:2112.15192)") · [[46]](https://doi.org/10.1287/trsc.2022.1173 "2021 Amazon Last Mile Routing Research Challenge: Data Set, Transportation Science 58(1):8–11")

⬅️ [Ch13](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch13-Experimental-Results) · ➡️ [Ch15](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch15-Ingestion-Framework-and-Roadmap)
