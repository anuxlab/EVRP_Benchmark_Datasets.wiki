# Ch18 · AI and the Future of the EVRP Ecosystem

⬅️ [Ch17](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch17-Research-Directions) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch19](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch19-Research-Methodology)

AI can enter the EVRP ecosystem at five points. For each we separate **what is demonstrated in the literature** from **what is a plausible direction** (marked 🔮).

```mermaid
flowchart LR
    F["1 Forecasting<br/>demand, prices, traffic"] --> O["2 Optimisation<br/>learned solvers"]
    O --> H["3 Heuristic design<br/>LLM-generated"]
    H --> S["4 Data and benchmarks<br/>generation, validation"]
    S --> A["5 Agents<br/>planning workflows"]
    A --> F
```

## 1. Forecasting inputs

Optimisation quality is bounded by input quality: demand cells $w_i$ for dark stores ([Ch11](Ch11-Quick-Commerce-and-Supply-Chain-Networks)), travel times, electricity prices $p(t)$ ([Ch04](Ch04-Energy-and-Charging-Models)), charger availability. Time-series and spatial ML models supply these. Evidence for EV-specific forecasts feeding routing is mostly in individual studies; 🔮 integrated "predict-then-optimise" pipelines with calibrated uncertainty are a promising direction.

## 2. Learned solvers (demonstrated)

- Attention-based policies trained with REINFORCE solve routing problems quickly [[59]](https://arxiv.org/abs/1803.08475 "Attention, Learn to Solve Routing Problems! (ICLR 2019, arXiv:1803.08475)").
- For EVRPTW, a deep-RL policy with graph embedding and attention has been reported to handle instances beyond what some existing approaches can solve [[60]](https://doi.org/10.1109/TITS.2021.3105232 "Deep reinforcement learning for the electric vehicle routing problem with time windows, IEEE T-ITS 23(8):11528–11538"); Edge-DIRECT targets heterogeneous EVRPTW [[62]](https://arxiv.org/abs/2407.01615 "Edge-DIRECT: DRL for heterogeneous EVRP with time-window constraints (arXiv:2407.01615)").
- RL4CO offers a common library and benchmark for such methods [[63]](https://doi.org/10.1145/3711896.3737433 "RL4CO: an extensive reinforcement learning for combinatorial optimization benchmark, KDD '25"), and RouteFinder trains one model over 48 VRP variants through attribute composition [[64]](https://arxiv.org/abs/2406.15007 "RouteFinder: towards foundation models for vehicle routing problems, TMLR (arXiv:2406.15007)").

**Limits.** Feasibility must be enforced by masking; generalisation to larger sizes and new distributions is imperfect; exact optimality is not provided. Hybrids (learned construction + local search) are the pragmatic compromise ([Ch05](Ch05-Solution-Methods)).

## 3. LLM-driven heuristic design (demonstrated on other problems)

FunSearch pairs a large language model with an evaluator to discover new programs for combinatorial problems [[65]](https://doi.org/10.1038/s41586-023-06924-6 "Mathematical discoveries from program search with large language models (FunSearch), Nature 625:468–475"), and Evolution of Heuristics (EoH) evolves heuristics for optimisation using LLMs [[66]](https://arxiv.org/abs/2401.02051 "Evolution of Heuristics: towards efficient automatic algorithm design using LLMs (ICML 2024, arXiv:2401.02051)"). 🔮 Applied to EVRP, the loop would be: propose a destroy/repair operator or charging-insertion rule → evaluate on the lab's validated instances → keep improvements. This is only meaningful if the **evaluation harness is trustworthy** — which is exactly what the benchmark platform provides ([Ch15](Ch15-Ingestion-Framework-and-Roadmap)).

## 4. AI for data and benchmarks 🔮

| Task | Idea | Safeguard |
|---|---|---|
| Schema inference for new datasets | LLM drafts a parser/card from a README | mandatory tests on real files; human review |
| Semantic validation | learned anomaly detection on instance statistics | deterministic rules remain the gate |
| Instance generation | generative models produce realistic derived instances | derived-dataset governance: parent, seed, assumptions |
| Literature mapping | LLM-assisted survey of new variants | citations verified by the authors |

## 5. Agentic workflows 🔮

An agent that reads a dataset card, runs acquisition in a sandbox, validates, opens a PR and files a licensing issue is a natural extension of the existing workflows. The gates (licence, checksum, review) stay **non-negotiable**: AI proposes, the pipeline verifies, humans approve.

## Risks and cautions

- **Evaluation leakage:** training on benchmark instances inflates results; keep test sets held out and record seeds.
- **Over-claiming:** a learned solver's speed is not evidence of feasibility; use an independent checker.
- **Provenance erosion:** generated data must never be mixed with source data without labels.
- **Reproducibility:** record model versions and prompts for any LLM-assisted step.

## Questions and answers

<details><summary><b>Q1. Will AI replace OR solvers for EVRP?</b></summary>

Current evidence points to complementarity: learned policies give fast good solutions and warm starts; exact and local-search methods provide bounds and refinement. Hybrid systems are the likely near-term pattern [[59]](https://arxiv.org/abs/1803.08475 "Attention, Learn to Solve Routing Problems! (ICLR 2019, arXiv:1803.08475)") [[60]](https://doi.org/10.1109/TITS.2021.3105232 "Deep reinforcement learning for the electric vehicle routing problem with time windows, IEEE T-ITS 23(8):11528–11538").
</details>

<details><summary><b>Q2. Can an LLM design a better EVRP heuristic?</b></summary>

LLM-driven program search has produced results on other combinatorial problems [[65]](https://doi.org/10.1038/s41586-023-06924-6 "Mathematical discoveries from program search with large language models (FunSearch), Nature 625:468–475") [[66]](https://arxiv.org/abs/2401.02051 "Evolution of Heuristics: towards efficient automatic algorithm design using LLMs (ICML 2024, arXiv:2401.02051)"); for EVRP it is an open research question and depends on a rigorous evaluation harness.
</details>

<details><summary><b>Q3. How should AI-generated instances be labelled?</b></summary>

As derived artifacts with parent datasets, generator version, parameters, seed and a statement of what formulation they represent ([Ch15](Ch15-Ingestion-Framework-and-Roadmap)).
</details>

<details><summary><b>Q4. Which AI step gives the quickest value to this lab?</b></summary>

Assisted drafting of dataset cards and parser tests — with deterministic validation and human review as the gate.
</details>

## Further reading

[[59]](https://arxiv.org/abs/1803.08475 "Attention, Learn to Solve Routing Problems! (ICLR 2019, arXiv:1803.08475)") · [[60]](https://doi.org/10.1109/TITS.2021.3105232 "Deep reinforcement learning for the electric vehicle routing problem with time windows, IEEE T-ITS 23(8):11528–11538") · [[63]](https://doi.org/10.1145/3711896.3737433 "RL4CO: an extensive reinforcement learning for combinatorial optimization benchmark, KDD '25") · [[64]](https://arxiv.org/abs/2406.15007 "RouteFinder: towards foundation models for vehicle routing problems, TMLR (arXiv:2406.15007)") · [[65]](https://doi.org/10.1038/s41586-023-06924-6 "Mathematical discoveries from program search with large language models (FunSearch), Nature 625:468–475") · [[66]](https://arxiv.org/abs/2401.02051 "Evolution of Heuristics: towards efficient automatic algorithm design using LLMs (ICML 2024, arXiv:2401.02051)")

⬅️ [Ch17](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch17-Research-Directions) · ➡️ [Ch19](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch19-Research-Methodology)
