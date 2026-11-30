# Ch17 · Research Directions and Open Problems

⬅️ [Ch16](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch16-Industry-Adoption) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch18](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch18-AI-and-the-Future)

This chapter is a map of places where a researcher could contribute. Items are grouped by theme; each states why it is open and which section of this wiki gives the background. Directions are hypotheses unless a citation says otherwise.

```mermaid
mindmap
  root((Open EVRP research))
    Modelling realism
      Joint nonlinear charging and capacitated stations
      Load, gradient and temperature energy
      Battery degradation
      Uncertainty and dynamics
    Infrastructure
      Charger siting with routing
      Dispersion and gathering of hubs
      Grid limits and tariffs
    Benchmarks
      Unified schema
      Semantic validators
      Best-known solutions provenance
      Real-data instances
    Algorithms
      Scalable exact methods
      Learning with feasibility guarantees
      Multi-objective cost emissions service
    Systems
      Reproducible pipelines
      Solver adapters
      Digital twins
```

## 1. Modelling realism

| Open question | Why open | Background |
|---|---|---|
| Joint models with **nonlinear charging + capacitated stations + time windows + mixed fleet** | benchmarks cover pieces separately | [[10]](https://doi.org/10.1016/j.trb.2017.02.004 "The electric vehicle routing problem with nonlinear charging function, Transportation Research Part B 103:87–110") [[11]](https://doi.org/10.1287/trsc.2021.1111 "The Electric Vehicle Routing Problem with Capacitated Charging Stations, Transportation Science 56(2):460–482") [[7]](https://doi.org/10.1016/j.ejor.2015.01.049 "Routing a mixed fleet of electric and conventional vehicles, EJOR 245(1):81–99"), [Ch04](Ch04-Energy-and-Charging-Models) |
| **Battery degradation** in routing cost | rarely in benchmark data | survey gaps in [[20]](https://doi.org/10.1080/21693277.2026.2728787 "A survey on the electric vehicle routing problem and its extensions: variants and algorithms") [[19]](https://doi.org/10.1016/j.rser.2021.111567 "Electric vehicle routing problem: a systematic review and a new comprehensive model with nonlinear energy recharging and consumption, Renewable & Sustainable Energy Reviews") |
| **Dynamic and stochastic** travel, demand and charger availability | static instances dominate | [[18]](https://www.sciencedirect.com/science/article/pii/S0360835221005544 "The electric vehicle routing problem and its variations: a literature review, Computers & Industrial Engineering") |
| **Time-variant prices and V2G** at fleet scale | few public instances | [[55]](https://doi.org/10.1016/j.trc.2021.103285 "Electric vehicle routing with charging/discharging under time-variant electricity prices, Transportation Research Part C 130:103285") [[31]](https://data.mendeley.com/datasets/dmnhggw478/1 "Mendeley Data, doi:10.17632/dmnhggw478.1") |
| **Gradient and weather** effects | data scarce | [[32]](https://data.mendeley.com/datasets/srfdbp2twv/1 "Mendeley Data, doi:10.17632/srfdbp2twv.1") |

## 2. Infrastructure and location

- **Co-design of chargers and routes.** Flow-refuelling models choose stations [[69]](https://doi.org/10.1016/j.seps.2004.03.001 "The flow-refueling location problem for alternative-fuel vehicles, Socio-Economic Planning Sciences 39(2):125–145"); routing models then use them. Joint optimisation closes the loop (location-routing [[70]](https://ideas.repec.org/a/eee/ejores/v238y2014i1p1-17.html "A survey of recent research on location-routing problems, EJOR 238(1):1–17")).
- **Dispersion and gathering of charging hubs.** Treat hub spacing and minimum utilisation explicitly using the models of [Ch10](Ch10-Dispersion-and-Gathering); empirical studies of their effect on EVRP route cost are, to our knowledge, scarce — a testable gap.
- **Quick-commerce design with electric last mile.** Combine the coverage radius $R_{\text{EV}}$ with throughput and spacing constraints ([Ch11](Ch11-Quick-Commerce-and-Supply-Chain-Networks)).

## 3. Benchmarks and data

1. **Semantic validators** implementing reachability and time-window consistency ([Ch07](Ch07-Data-Formats-and-Parsers)).
2. **Canonical, lossless schema** with units and missingness.
3. **Best-known-solution provenance:** separate proven optima from upper bounds.
4. **Real-world-derived EV instances.** Real route datasets exist for non-electric routing [[40]](https://doi.org/10.1287/trsc.2022.1173 "2021 Amazon Last Mile Routing Research Challenge: Data Set, Transportation Science 58(1):8–11"); EV analogues with charging data are scarce.
5. **Derived-instance governance:** parent ID, transformation, seed.

## 4. Algorithms

- **Scalable exact methods** beyond ~100 customers for nonlinear-charging EVRPTW (state of the art in the cited exact work covers up to 100 customers for linear charging [[9]](https://doi.org/10.1287/opre.2016.1535 "Exact algorithms for electric vehicle-routing problems with time windows, Operations Research 64(6):1388–1405")).
- **Feasibility-guaranteed learning:** masking, repair layers, hybrid learning + local search [[54]](https://doi.org/10.1109/TITS.2021.3105232 "Deep reinforcement learning for the electric vehicle routing problem with time windows, IEEE T-ITS 23(8):11528–11538") [[56]](https://arxiv.org/abs/2407.01615 "Edge-DIRECT: DRL for heterogeneous EVRP with time-window constraints (arXiv:2407.01615)").
- **Multi-objective** cost / emissions / service level trade-offs.
- **Standardised solution checking** across variants.

## 5. Systems and reproducibility

- **Immutable run manifests** (commit, dataset release, checksum, solver, seed, hardware).
- **Statistical protocols** for stochastic solvers.
- **Digital twins** of depots and charging sites for what-if analysis.

## Suggested starter projects

| Level | Project | Deliverable |
|---|---|---|
| Beginner | Implement the reachability check of [Ch07](Ch07-Data-Formats-and-Parsers) for all 109 instances | validator + report |
| Intermediate | Solve EVRP-002 small instances with OR-Tools and compare to published values | solver adapter + comparison |
| Intermediate | Derive time-windowed variants of EVRP-001 with documented seeds | derived-dataset card |
| Advanced | Study how station dispersion/gathering constraints change route cost | experiment + paper |
| Advanced | Add a nonlinear-charging feasibility checker | checker + tests |

## Questions and answers

<details><summary><b>Q1. What is the most valuable missing benchmark?</b></summary>

One combining realistic energy, nonlinear charging, station capacity and time windows with real demand patterns and a published feasibility checker.
</details>

<details><summary><b>Q2. Where can the lab contribute most quickly?</b></summary>

Semantic validation and the unified loader — cheap, high-impact infrastructure that every EVRP paper needs.
</details>

<details><summary><b>Q3. Is learning-based EVRP ready for production?</b></summary>

Research shows promising speed and quality on benchmark distributions [[54]](https://doi.org/10.1109/TITS.2021.3105232 "Deep reinforcement learning for the electric vehicle routing problem with time windows, IEEE T-ITS 23(8):11528–11538") [[58]](https://arxiv.org/abs/2406.15007 "RouteFinder: towards foundation models for vehicle routing problems, TMLR (arXiv:2406.15007)"), but guarantees on feasibility and robustness under distribution shift remain open ([Ch18](Ch18-AI-and-the-Future)).
</details>

## Further reading

[[18]](https://www.sciencedirect.com/science/article/pii/S0360835221005544 "The electric vehicle routing problem and its variations: a literature review, Computers & Industrial Engineering") · [[20]](https://doi.org/10.1080/21693277.2026.2728787 "A survey on the electric vehicle routing problem and its extensions: variants and algorithms") · [[19]](https://doi.org/10.1016/j.rser.2021.111567 "Electric vehicle routing problem: a systematic review and a new comprehensive model with nonlinear energy recharging and consumption, Renewable & Sustainable Energy Reviews") · [[17]](https://doi.org/10.1287/trsc.2015.0646 "Goods distribution with electric vehicles: review and research perspectives, Transportation Science 50(1):3–22")

⬅️ [Ch16](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch16-Industry-Adoption) · ➡️ [Ch18](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch18-AI-and-the-Future)
