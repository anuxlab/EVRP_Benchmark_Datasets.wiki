# Ch08 · Frameworks and Tools — A Practical Comparison

⬅️ [Ch07](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch07-Data-Formats-and-Parsers) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch09](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch09-Facility-Location-Foundations)

Choosing a tool means matching **problem features** (battery, charging, windows, fleet) to what a library supports natively. This chapter compares the main open-source and commercial options and the data tooling around them. Capabilities are summarised from each project's own documentation or paper; always check the current release.

## Landscape

```mermaid
flowchart TD
    A["Need"] --> B{"Problem type"}
    B -->|"CVRP / VRPTW, best quality"| C["PyVRP, HGS-CVRP"]
    B -->|"rich constraints, quick prototyping"| D["OR-Tools routing, jsprit"]
    B -->|"service / API, field operations"| E["VROOM, Timefold"]
    B -->|"TSP and constrained TSP/VRP"| F["LKH-3"]
    B -->|"EV charging for fixed routes"| G["frvcpy"]
    B -->|"learning-based research"| H["RL4CO, RouteFinder"]
    C & D & E & F & G & H --> I["Instances: VRPLIB, CVRPLIB, VRP-REP, this repo"]
```

## Comparison

| Tool | Type / language | What it does well | Electric-vehicle support | Source |
|---|---|---|---|---|
| **PyVRP** | open source, Python + C++ (MIT) | hybrid genetic search; reported state-of-the-art quality on CVRP and VRPTW, and used as the basis for competition-winning entries according to its paper | no native battery model; extensible in Python | [[51]](https://doi.org/10.1287/ijoc.2023.0055 "PyVRP: a high-performance VRP solver package, INFORMS Journal on Computing 36(4):943–955") [[52]](https://github.com/PyVRP/PyVRP "PyVRP (GitHub)") |
| **HGS-CVRP** | open source, C++ | reference HGS implementation with SWAP* neighbourhood | none | [[49]](https://doi.org/10.1016/j.cor.2021.105643 "Hybrid genetic search for the CVRP: open-source implementation and SWAP* neighborhood, Computers & Operations Research 140:105643") [[50]](https://github.com/vidalt/HGS-CVRP "HGS-CVRP open-source implementation (GitHub)") |
| **OR-Tools Routing** | open source, C++/Python/Java/C# | versatile: TSP, VRP with capacities, time windows, dropped visits; resource dimensions | model battery as a *cumulative dimension*; recharging by optional visits to station nodes (modelling effort) | [[53]](https://developers.google.com/optimization/routing "Routing library documentation") |
| **LKH-3** | open source, C | very strong for TSP and constrained TSP/VRP | none | [[54]](http://webhotel4.ruc.dk/~keld/research/LKH-3/ "LKH-3: extension of the Lin–Kernighan–Helsgaun solver for constrained TSP and VRP") |
| **VROOM** | open source, C++ engine | fast routing optimisation service with vehicle/job/shipment model | none documented here | [[55]](https://github.com/VROOM-Project/vroom "Vehicle Routing Open-source Optimization Machine (GitHub)") |
| **jsprit** | open source, Java | flexible toolkit for rich VRPs | none native | [[56]](https://github.com/graphhopper/jsprit "jsprit — Java toolkit for rich VRPs (GitHub)") |
| **Timefold Solver** | open source solver + commercial platform | constraint-based planning; CVRP/CVRPTW models; field service routing | modelled as custom constraints | [[57]](https://docs.timefold.ai/timefold-solver/0.8.x/use-cases-and-examples/vehicle-routing/vehicle-routing "Timefold Solver documentation — vehicle routing") [[101]](https://cloud.google.com/customers/timefold "Timefold optimizes scheduling at scale with Google Cloud (customer story)") |
| **frvcpy** | open source, Python | exact solver for the *fixed route vehicle charging problem* | ✅ the dedicated EV tool | [[22]](https://github.com/nkullman/frvcpy "frvcpy: an open-source solver for the fixed route vehicle charging problem") |
| **RL4CO** | open source, PyTorch | modular RL for combinatorial optimisation, many environments | environments you extend | [[63]](https://doi.org/10.1145/3711896.3737433 "RL4CO: an extensive reinforcement learning for combinatorial optimization benchmark, KDD '25") |
| **RouteFinder** | open source research code | one model across 48 VRP variants via attribute composition | none native | [[64]](https://arxiv.org/abs/2406.15007 "RouteFinder: towards foundation models for vehicle routing problems, TMLR (arXiv:2406.15007)") |

*Support for a "native" EV model means a first-class battery/charging abstraction; every tool above can be extended to approximate one.*

## Data tooling

| Tool | Role |
|---|---|
| **VRPLIB** [[58]](https://github.com/leonlan/VRPLIB "VRPLIB — Python reader/writer for VRP instance formats (GitHub)") | read/write VRP instance formats; used by PyVRP to compute distances |
| **CVRPLIB** [[33]](http://vrp.galgos.inf.puc-rio.br/ "CVRPLIB — benchmark instances for the CVRP (Uchoa et al.)") | hosted CVRP benchmark set with best known solutions |
| **VRP-REP** [[25]](https://www.vrp-rep.org/ "The Vehicle Routing Problem Repository") | repository + common instance specification |
| **`evrp_bench` (this repo)** [[104]](https://github.com/anuxlab/EVRP_Benchmark_Datasets "anuxlab/EVRP_Benchmark_Datasets") | EVRP-specific parsers, provenance, validation, acquisition gates |

## Recommended stacks

| Goal | Stack |
|---|---|
| Quick EVRP baseline | OR-Tools with battery dimension + station nodes → compare to the E-CVRP files |
| Strong CVRP/VRPTW engine to extend with EV | PyVRP (Python-level customisation) + FRVCP post-processing via frvcpy |
| Exact check on small instances | MILP of [Ch02](Ch02-From-TSP-to-EVRP) in a general solver |
| Learning research | RL4CO environment + EVRPTW masking as in [[60]](https://doi.org/10.1109/TITS.2021.3105232 "Deep reinforcement learning for the electric vehicle routing problem with time windows, IEEE T-ITS 23(8):11528–11538") |
| Production service | Timefold or a self-hosted engine; see [Ch16](Ch16-Industry-Adoption) |

## Questions and answers

<details><summary><b>Q1. Is there one open-source solver for the full EVRPTW with nonlinear charging?</b></summary>

Not as a mainstream drop-in. Research codes exist per paper; the practical route is to extend a general framework or combine a routing metaheuristic with a charging sub-solver [[22]](https://github.com/nkullman/frvcpy "frvcpy: an open-source solver for the fixed route vehicle charging problem").
</details>

<details><summary><b>Q2. Which is "best": OR-Tools or PyVRP?</b></summary>

They optimise different goals: OR-Tools offers broad modelling convenience; PyVRP is specialised for CVRP/VRPTW and reports state-of-the-art quality on those [[51]](https://doi.org/10.1287/ijoc.2023.0055 "PyVRP: a high-performance VRP solver package, INFORMS Journal on Computing 36(4):943–955"). Benchmark on your own instances with equal time limits.
</details>

<details><summary><b>Q3. Why does the lab not bundle a solver yet?</b></summary>

Solver comparison requires aligned objectives, tolerances, seeds and feasibility checkers first ([Ch19](Ch19-Research-Methodology)). Adapters are Phase V of the roadmap.
</details>

<details><summary><b>Q4. Can I use these tools on the free runners?</b></summary>

For small experiments, yes — a standard public Linux runner has 4 vCPUs and 16 GB RAM [[102]](https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners: supported runners and hardware resources"). Heavy benchmark campaigns belong on dedicated hardware ([Ch14](Ch14-Limitations-and-Reality-Gap)).
</details>

## Further reading

[[51]](https://doi.org/10.1287/ijoc.2023.0055 "PyVRP: a high-performance VRP solver package, INFORMS Journal on Computing 36(4):943–955") · [[53]](https://developers.google.com/optimization/routing "Routing library documentation") · [[63]](https://doi.org/10.1145/3711896.3737433 "RL4CO: an extensive reinforcement learning for combinatorial optimization benchmark, KDD '25") · [[49]](https://doi.org/10.1016/j.cor.2021.105643 "Hybrid genetic search for the CVRP: open-source implementation and SWAP* neighborhood, Computers & Operations Research 140:105643")

⬅️ [Ch07](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch07-Data-Formats-and-Parsers) · ➡️ [Ch09](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch09-Facility-Location-Foundations)
