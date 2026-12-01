# Ch13 · Experimental Results — What the Runs Showed

⬅️ [Ch12](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch12-Lab-Design-and-Strategy) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch14](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch14-Limitations-and-Reality-Gap)

This chapter reports what the supplied run artifacts actually contain. Run history is in the project's Actions tab [[105]](https://github.com/anuxlab/EVRP_Benchmark_Datasets/actions "GitHub Actions runs — anuxlab/EVRP_Benchmark_Datasets").

## Run timeline

```mermaid
timeline
    title Evidence from CI runs and development versions
    v0.3.1 : Fix - checkout before creating report directories : Fix - issue-handler expressions
    2 Nov 2026 : Run 41391970434 - validate job - 7 tests passed
               : Run 41395709447 - smoke tests
               : Run 41395766462 - custom validation
    v0.4.0 : Acquisition package - adapters, licence gates, staging, PR promotion : 18 tests pass locally
    Latest : Run 41397493333 - standard level
           : Run 41397615476 - strict level - 13 tests passed
```

| Run | Workflow | Level / mode | Result | Instances | Notes |
|---|---|---|---|---:|---|
| `41391970434` | validation job log | — | ✅ 7 tests passed; registry validation passed | 109 | earliest supplied log, 2 Nov 2026 |
| `41395709447` | smoke tests | — | ✅ | 109 | after v0.3.1 corrections |
| `41395766462` | custom validation | all / all | ✅ | 109 | issue created and closed by user |
| `41397493333` | custom validation (#2) | standard, dataset `all` | ✅ | 109 | commit `66c565e` |
| `41397615476` | custom validation (#3) | **strict**, dataset `all` | ✅ **13 passed** | 109 | commit `66c565e` |

Run-level details of the strict run: trigger `workflow_dispatch`, dataset `all`, problem variant `all`, instance mode `all`, max instances `0` (no limit), fail-on-empty `false`.

## What the strict run reported

| Measure | Value |
|---|---:|
| Files discovered | 109 |
| Passed / failed | **109 / 0** |
| `mavrovouniotis_evrp` files | 17 |
| `schneider_evrptw_tabular` files | 92 |
| Datasets selected (registry) | 15 |
| Datasets with local files | 2 (`EVRP-001`, `EVRP-002`) |
| Selected datasets *without* local files | 13 |
| Filtered out by problem variant | 0 |

The 13 selected-but-empty datasets are surfaced explicitly in the report rather than hidden — an example of the "never overstate" principle.

## Failures that taught something

| Issue | Cause | Fix / lesson |
|---|---|---|
| Report directories vanished | `actions/checkout` cleaned the workspace after directories were created | check out first, then create directories (v0.3.1) |
| Issue handler errors | wrong GitHub Actions expression/input syntax | corrected environment/input expressions |
| Mendeley credentials | v0.4.0 workflow exposed a `MENDELEY_ACCESS_TOKEN`, while repository secrets were client ID and secret; script did not exchange them | requires an OAuth client-credentials exchange and a live test; **not** claimed complete |

## Quantifying the evidence

![Corpus status](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-corpus-status.png)
*Figure 13.1 — Local vs published instance counts (log scale). Original; registry data.*

Coverage of the catalogue is small: 2 of 15 collections have local files, and the 109 validated instances compare with, for instance, 360 instances defined by the two DIMACS-derived sets (120 + 240) [[23]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem "Implementation Challenge: Electric Vehicle Routing Problem (nonlinear charging, capacitated stations)") and about 3000 in the two-echelon collection [[15]](https://doi.org/10.1016/j.dib.2025.111470 "A dataset for two-echelon electric vehicle routing problems, Data in Brief 60:111470") — none of which are ingested yet.

## Interpretation

1. **Pipeline reliability:** the validation and reporting workflows ran to completion repeatedly with identical results (109/109) across levels.
2. **Governance:** licence gates and the explicit 13-dataset gap show the design works as intended.
3. **Not shown:** live acquisition from every source, solver performance, semantic feasibility, or timing under load.

## Questions and answers

<details><summary><b>Q1. Why are tests 7, 13 and 18 different?</b></summary>

The suite grew with the code: 7 in the first supplied log, 13 in the latest CI run, and 18 in the local v0.4.0 acceptance run. They are snapshots of different commits, not contradictory results.
</details>

<details><summary><b>Q2. Is "strict" more demanding than "standard"?</b></summary>

It is the higher validation level exposed by the workflow; both gave 109 passes on the current corpus. Stronger semantic rules would be the natural content of a future "strict" level ([Ch07](Ch07-Data-Formats-and-Parsers)).
</details>

<details><summary><b>Q3. What does "fail on empty: false" mean for the all-datasets run?</b></summary>

An empty selection (e.g. a dataset with no local files) does not fail the job; it is reported instead. Setting it to true turns missing data into a failure.
</details>

<details><summary><b>Q4. Why not publish timing numbers?</b></summary>

Shared runners vary; the jobs finish in seconds on a 109-file corpus, so timing says little. Benchmarking runtimes belongs on controlled hardware.
</details>

## Further reading

[[105]](https://github.com/anuxlab/EVRP_Benchmark_Datasets/actions "GitHub Actions runs — anuxlab/EVRP_Benchmark_Datasets") · [[104]](https://github.com/anuxlab/EVRP_Benchmark_Datasets "anuxlab/EVRP_Benchmark_Datasets") · [[102]](https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners: supported runners and hardware resources")

⬅️ [Ch12](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch12-Lab-Design-and-Strategy) · ➡️ [Ch14](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch14-Limitations-and-Reality-Gap)
