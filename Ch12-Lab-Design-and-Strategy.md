# Ch12 · The Simulation Lab — Design and Strategy

⬅️ [Ch11](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch11-Quick-Commerce-and-Supply-Chain-Networks) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch13](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch13-Experimental-Results)

## The idea

Production data platforms rely on a small set of engineering habits: declarative pipelines, isolated jobs, secrets injected at run-time, staged data, validation gates, artifact retention, failure notification and **reviewed** promotion into the main branch. The lab asks: *can those habits be exercised on free, ephemeral infrastructure well enough to make a benchmark platform trustworthy?*

GitHub-hosted runners are the testbed. For public repositories a standard Linux runner offers 4 vCPUs, 16 GB RAM and 14 GB SSD, and its use is free [[102]](https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners: supported runners and hardware resources"); individual jobs are limited to 6 hours and artifacts are retained 90 days by default [[103]](https://docs.github.com/en/actions/reference/usage-limits-billing-and-administration "Actions usage limits, billing and administration (job time limit, artifact retention)"). In the supplied logs the runner image is an Ubuntu VM on x86-64 with Python 3.14.4 (strict run).

## What the lab can and cannot simulate

| Can simulate | Cannot (or only poorly) simulate |
|---|---|
| declarative workflows, inputs, matrix selections | persistent storage or a production object store |
| isolated, ephemeral jobs; staged data; checksums | long-running research jobs (6-hour cap per job) [[103]](https://docs.github.com/en/actions/reference/usage-limits-billing-and-administration "Actions usage limits, billing and administration (job time limit, artifact retention)") |
| secret injection and licence gates | HPC-scale benchmark campaigns (4 vCPU, 16 GB) [[102]](https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners: supported runners and hardware resources") |
| parser, registry and corpus-inventory validation | real-time fleet operations, telematics, charger APIs |
| artifacts, reports, PR-based promotion, issue triage | stable timing measurements (shared, variable hardware) |
| deterministic dataset/instance selection | a live scheduler or streaming system |

## The four workflows

```mermaid
flowchart TD
    subgraph WF1["Workflow 1 - smoke tests"]
      A1["parse corpus / examples"] --> A2["JSON · CSV · MD reports"]
    end
    subgraph WF2["Workflow 2 - custom validation"]
      B1["inputs: dataset, variant,<br/>mode, names, max, level"] --> B2["selected_paths"] --> B3["reports + logs"]
    end
    subgraph WF3["Workflow 3 - acquisition"]
      C1["one source per dispatch"] --> C2["adapter to staging"] --> C3{"licence gate"}
      C3 -->|verified| C4["validate, then PR"]
      C3 -->|manual_review| C5["licensing-review issue"]
    end
    subgraph WF4["Workflow 4 - PR validation"]
      D1["tests"] --> D2["registry checks"] --> D3["corpus inventory"]
    end
```

| Workflow | File | Purpose | Notes |
|---|---|---|---|
| 1 | `dataset-smoke-tests.yml` | fast regression gate | not a solver benchmark |
| 2 | `custom-benchmark-validation.yml` | user-directed repeatable inspection | `all` / `representative` / `custom`, exact filenames, max instances, level (`standard`/`strict`), fail-on-empty |
| 3 | `dataset-acquisition.yml` | one source per run with adapter, staging, SHA-256, licence gate | PR or licensing issue; artifacts retained |
| 4 | `pr-validation.yml` | tests + registry + inventory on proposed changes | runs **no** optimisation solvers |

## The 12-step lifecycle

![Lifecycle](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-lifecycle.png)
*Figure 12.1 — The eight-gate view of the intended 12-step lifecycle (catalogue → licence → acquire → integrity → parse → validate → report → PR). Original.*

(1) catalogue a source; (2) inspect the primary paper and release; (3) assess licence and redistribution; (4) acquire into ephemeral staging; (5) archive-safety and integrity checks; (6) identify and parse candidate files; (7) produce a validation report; (8) stage only eligible files; (9) run tests; (10) open a pull request; (11) review and merge; (12) update registry, manifest and counts.

**Archive safety.** Download goes to temporary staging; archives are inspected for unsafe members (path traversal such as `../`) *before* extraction, and nothing is written to the canonical corpus until validation and review.

## Experiment design principles

1. **Evidence before counts.** A dataset count advances only when the corresponding evidence exists (source, licence, checksum, parser pass, reviewed PR).
2. **Separate structure from feasibility.** Parser pass ≠ solvable; solvable ≠ optimal.
3. **Separate CI from campaigns.** Smoke tests are cheap and frequent; benchmark campaigns are run elsewhere.
4. **Everything leaves a trace.** Run metadata (commit SHA, inputs, level), runner logs and report artifacts accompany each run.

## Mapping to real-world engineering practice

| Lab element | Production analogue |
|---|---|
| workflow YAML | pipeline-as-code (Airflow/Dagster/CI) |
| ephemeral runner | container/VM job with no persistent state |
| `manual_review` gate | data-governance / legal approval |
| artifacts + 90-day retention | build artifacts, lineage logs |
| PR promotion | change management and code review |
| issue triage on failure | incident tickets / on-call alerts |

## Questions and answers

<details><summary><b>Q1. Why not run the experiments locally?</b></summary>

Local runs depend on one person's environment. A hosted, ephemeral runner with logged commands makes the pipeline reproducible by anyone and tests the automation itself.
</details>

<details><summary><b>Q2. Why one dataset per acquisition run?</b></summary>

It isolates failures, keeps licence decisions per source, and makes each run's artifacts attributable to one adapter.
</details>

<details><summary><b>Q3. Does a green run prove the data are correct?</b></summary>

No. It proves the checks defined in that run passed. Semantic checks ([Ch07](Ch07-Data-Formats-and-Parsers)) and solver feasibility ([Ch15](Ch15-Ingestion-Framework-and-Roadmap)) extend the evidence.
</details>

<details><summary><b>Q4. Why are workflow dispatch lists static?</b></summary>

GitHub's dispatch choice lists are authored in YAML and do not auto-track registry additions, so new datasets require a workflow edit or an alternative interface — a documented limitation ([Ch14](Ch14-Limitations-and-Reality-Gap)).
</details>

## Further reading

[[102]](https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners: supported runners and hardware resources") · [[103]](https://docs.github.com/en/actions/reference/usage-limits-billing-and-administration "Actions usage limits, billing and administration (job time limit, artifact retention)") · [[104]](https://github.com/anuxlab/EVRP_Benchmark_Datasets "anuxlab/EVRP_Benchmark_Datasets") · [[105]](https://github.com/anuxlab/EVRP_Benchmark_Datasets/actions "GitHub Actions runs — anuxlab/EVRP_Benchmark_Datasets")

⬅️ [Ch11](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch11-Quick-Commerce-and-Supply-Chain-Networks) · ➡️ [Ch13](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch13-Experimental-Results)
