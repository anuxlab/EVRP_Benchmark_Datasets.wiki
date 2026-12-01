# Ch01 · Introduction, Goals and Objectives

🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ Next: [Ch02 From TSP to EVRP](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch02-From-TSP-to-EVRP)

> **In one sentence.** This project builds a *provenance-first benchmark platform* for the **Electric Vehicle Routing Problem (EVRP)** — a way to find, legally acquire, validate, cite and reuse the datasets the research community uses — and uses free GitHub Actions runners as a deployment-like laboratory to test how reliable that platform really is.

## Motivation

Electric fleets are moving from pilots to the core of last-mile delivery. Amazon, for example, reports more than 40,000 custom Rivian delivery vans in service as of mid-2026, against an original order of 100,000 vans by 2030 [[95]](https://www.supplychain247.com/article/amazon-rivian-electric-delivery-van-fleet-40000/transportation "Amazon's Rivian electric delivery van fleet tops 40,000") [[96]](https://insideevs.com/news/803324/rivian-van-amazon-fleet-update-q2-2026/ "Amazon added 10,000 Rivian electric vans in just six months"). Every one of those vehicles raises routing questions that a diesel van does not: *how far can it go on the charge it has, where and for how long must it recharge, and what does that do to delivery time windows and cost?*

Researchers have answered these questions with a fast-growing family of **EVRP formulations** — from the first Green VRP [[5]](https://doi.org/10.1016/j.tre.2011.08.001 "A Green Vehicle Routing Problem, Transportation Research Part E 48(1):100–114") and the EVRP with time windows [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520") to nonlinear charging [[10]](https://doi.org/10.1016/j.trb.2017.02.004 "The electric vehicle routing problem with nonlinear charging function, Transportation Research Part B 103:87–110"), capacitated stations [[11]](https://doi.org/10.1287/trsc.2021.1111 "The Electric Vehicle Routing Problem with Capacitated Charging Stations, Transportation Science 56(2):460–482"), two-echelon networks [[14]](https://doi.org/10.3390/app12031014 "Variable neighborhood search for the two-echelon electric vehicle routing problem with time windows, Applied Sciences 12(3):1014") and vehicle-to-grid pricing [[61]](https://doi.org/10.1016/j.trc.2021.103285 "Electric vehicle routing with charging/discharging under time-variant electricity prices, Transportation Research Part C 130:103285"). Recent surveys classify dozens of variants by objective, constraint and solution approach [[18]](https://www.sciencedirect.com/science/article/pii/S0360835221005544 "The electric vehicle routing problem and its variations: a literature review, Computers & Industrial Engineering") [[19]](https://doi.org/10.1016/j.rser.2021.111567 "Electric vehicle routing problem: a systematic review and a new comprehensive model with nonlinear energy recharging and consumption, Renewable & Sustainable Energy Reviews") [[20]](https://doi.org/10.1080/21693277.2026.2728787 "A survey on the electric vehicle routing problem and its extensions: variants and algorithms").

That diversity creates a practical problem. Benchmark instances live in different repositories (Mendeley Data, VRP-REP, DIMACS, Zenodo, Dryad, GitHub), in different file formats, under different licences, with different assumptions about what "energy" and "charging" mean. A solver paper that reports results on "EVRP benchmarks" is only reproducible if a reader can answer five questions:

1. **Which problem does this instance actually represent?**
2. **Which release and paper introduced it?**
3. **What is its licence and may it be redistributed?**
4. **Which fields does it contain, and which parser read them?**
5. **Can another researcher reproduce exactly the same corpus snapshot?**

This wiki, and the repository behind it [[104]](https://github.com/anuxlab/EVRP_Benchmark_Datasets "anuxlab/EVRP_Benchmark_Datasets"), exist to make those answers explicit and machine-checkable.

## Research questions

| # | Question | Where answered |
|---|---|---|
| RQ1 | What EVRP problem families exist, and which benchmark collections represent them? | [Ch03](Ch03-EVRP-Variants-and-Taxonomy), [Ch06](Ch06-Benchmark-Landscape) |
| RQ2 | What are the mathematical foundations — routing, energy, charging, location? | [Ch02](Ch02-From-TSP-to-EVRP), [Ch04](Ch04-Energy-and-Charging-Models), [Ch09](Ch09-Facility-Location-Foundations), [Ch10](Ch10-Dispersion-and-Gathering) |
| RQ3 | Which solution methods and open-source frameworks are available? | [Ch05](Ch05-Solution-Methods), [Ch08](Ch08-Frameworks-and-Tools) |
| RQ4 | Can a *free* CI environment host a trustworthy ingestion and validation pipeline? | [Ch12](Ch12-Lab-Design-and-Strategy), [Ch13](Ch13-Experimental-Results) |
| RQ5 | How far is the simulation from real industrial deployments? | [Ch14](Ch14-Limitations-and-Reality-Gap), [Ch16](Ch16-Industry-Adoption) |
| RQ6 | How can the platform scale to many datasets with one ingestion framework? | [Ch15](Ch15-Ingestion-Framework-and-Roadmap) |
| RQ7 | Where could research — including AI — take the field next? | [Ch17](Ch17-Research-Directions), [Ch18](Ch18-AI-and-the-Future) |

## Goals and objectives

The project defines six objectives. Success is **not** the number of files; a collection counts only when it has provenance, lawful use conditions, validated structure, clear problem semantics, stable identifiers and a reproducible validation record.

| Objective | Intent | Concrete mechanism in the repository |
|---|---|---|
| **A — Curate the landscape** | Catalogue sources with stable IDs, DOIs, formulation metadata, instance counts and status | `data/registry/evrp_dataset_registry.json` (15 records, `EVRP-001 … EVRP-015`) |
| **B — Preserve provenance & legal clarity** | Public accessibility ≠ permission to redistribute | licence gates `verified` / `manual_review` in `acquisition/sources.json` |
| **C — Repeatable acquisition** | Source-specific adapters, staging, hashes, safe archives | `scripts/acquire_dataset.py`, `dataset-acquisition.yml` |
| **D — Validate structurally and semantically** | Parser success is kept separate from feasibility | `src/evrp_bench/parsers.py`, `runner.py` |
| **E — Reproduce experiments** | Deterministic selection by dataset, variant, instance, level | `custom-benchmark-validation.yml` |
| **F — Operational maintainability** | Tests, artifacts, issue triage, PR-based promotion | `pr-validation.yml`, issue templates |

## Approach in brief

```mermaid
flowchart LR
    A["Catalogue<br/>sources"] --> B["Licence<br/>gate"]
    B --> C["Acquire into<br/>ephemeral staging"]
    C --> D["Integrity<br/>checks"]
    D --> E["Parse &<br/>validate"]
    E --> F["Report<br/>JSON·CSV·MD"]
    F --> G["Pull request<br/>& review"]
    G --> H["Registry &<br/>manifest update"]
    style B fill:#fde68a,stroke:#b45309
    style G fill:#bbf7d0,stroke:#15803d
```

![Evidence-gated ingestion lifecycle](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-lifecycle.png)
*Figure 1.1 — The evidence-gated ingestion lifecycle (original figure). A count advances only when evidence for the next gate exists.*

The platform runs on **GitHub-hosted runners** — ephemeral Linux virtual machines. For public repositories, a standard Linux runner provides 4 vCPUs, 16 GB RAM and 14 GB SSD, and standard runner use is free [[102]](https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners: supported runners and hardware resources"); each job is capped at 6 hours and artifacts are retained 90 days by default [[103]](https://docs.github.com/en/actions/reference/usage-limits-billing-and-administration "Actions usage limits, billing and administration (job time limit, artifact retention)"). That is a tiny, constrained environment compared with a production data platform — which is exactly why it is useful as a *discipline*: if the ingestion lifecycle is reproducible here, its automation, governance and repeatability claims are testable by anyone.

## Outcomes at a glance

| Dimension | Status | Evidence |
|---|---|---|
| Curated source collections | **15** (12 freight EVRP/VRP + 3 adjacent) | registry snapshot, 2 Nov 2026 |
| Locally integrated collections | **2** (EVRP-001 17 files, EVRP-002 92 files) | `data/manifest.json` |
| Parser-validated instances | **109 / 109** (structural only) | CI report artifacts, [Ch13](Ch13-Experimental-Results) |
| Workflows | **4** (smoke, custom validation, acquisition, PR validation) | `.github/workflows/` |
| Unit tests | **18** pass locally at v0.4.0; **13** in the latest supplied CI run | [Ch13](Ch13-Experimental-Results) |
| Remaining catalogue-only collections | **13** | [Ch06](Ch06-Benchmark-Landscape) |
| Solver benchmarking / leaderboard | **not started** | [Ch14](Ch14-Limitations-and-Reality-Gap) |

![Corpus coverage](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-corpus-status.png)
*Figure 1.2 — Catalogue coverage versus locally validated instances for a subset of collections (original; data from the registry).*

> ⚠️ **Reading the numbers correctly.** "109/109 passed" means every local file was *parsed* and passed structural checks. It does **not** mean every instance is feasible, that published results were reproduced, or that any solver was run.

## How to read this wiki

- **New to EVRP?** Read Ch02 → Ch03 → Ch04, then Ch06.
- **Want to use or extend the datasets?** Ch06 → Ch07 → Ch15.
- **Choosing a solver or tool?** Ch05 → Ch08.
- **Interested in facility location, dark stores or quick commerce?** Ch09 → Ch10 → Ch11.
- **Evaluating the simulation lab?** Ch12 → Ch13 → Ch14.
- **Looking for research topics?** Ch17 → Ch18 → Ch19.

Conventions: numbered links such as [[2]](https://epubs.siam.org/doi/book/10.1137/1.9781611973594 "Vehicle Routing: Problems, Methods, and Applications, 2nd ed., SIAM") open the source directly and are all listed in [References](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/References); mathematics uses GitHub LaTeX (`$x^2$` inline, `$$ … $$` display); Mermaid diagrams render natively; figures are original unless credited.

## Questions and answers

<details><summary><b>Q1. Why a "benchmark platform" instead of just a folder of files?</b></summary>

Because reproducibility depends on metadata, not bytes. Two files with identical content can come from different releases and licences, and results are comparable only if problem formulation, units, objective and stopping rules are aligned. The registry records these so the same corpus can be rebuilt and cited.
</details>

<details><summary><b>Q2. Why use GitHub Actions as the "lab"?</b></summary>

It is free for public repositories [[102]](https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners: supported runners and hardware resources"), declarative, isolated per job, and publicly auditable. It mimics selected CI/CD practices from production data engineering (staged data, gates, artifacts, reviewed promotion) at a bounded resource budget. It does **not** mimic production scale ([Ch14](Ch14-Limitations-and-Reality-Gap)).
</details>

<details><summary><b>Q3. Is the project a solver library?</b></summary>

No. It is a data and validation layer that solvers can plug into later. Solver adapters and a leaderboard are future phases ([Ch15](Ch15-Ingestion-Framework-and-Roadmap)); mature open-source solvers already exist ([Ch08](Ch08-Frameworks-and-Tools)).
</details>

<details><summary><b>Q4. What does "provenance-first" mean in practice?</b></summary>

Every instance carries a chain: dataset ID → snapshot ID → DOI/URL → citation IDs → local path → SHA-256. The runner attaches this chain to each record (see `attach_provenance` in `runner.py`, [Ch07](Ch07-Data-Formats-and-Parsers)).
</details>

## Further reading

- Kucukoglu et al. literature review [[18]](https://www.sciencedirect.com/science/article/pii/S0360835221005544 "The electric vehicle routing problem and its variations: a literature review, Computers & Industrial Engineering") · Pelletier et al. on goods distribution with EVs [[17]](https://doi.org/10.1287/trsc.2015.0646 "Goods distribution with electric vehicles: review and research perspectives, Transportation Science 50(1):3–22") · the DIMACS EVRP challenge page [[23]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem "Implementation Challenge: Electric Vehicle Routing Problem (nonlinear charging, capacitated stations)").
- Toth & Vigo's handbook for the general VRP background [[2]](https://epubs.siam.org/doi/book/10.1137/1.9781611973594 "Vehicle Routing: Problems, Methods, and Applications, 2nd ed., SIAM").

🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch02 From TSP to EVRP](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch02-From-TSP-to-EVRP)
