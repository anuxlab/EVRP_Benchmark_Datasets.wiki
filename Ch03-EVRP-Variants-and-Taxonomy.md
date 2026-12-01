# Ch03 · EVRP Variants and Problem Taxonomy

⬅️ [Ch02](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch02-From-TSP-to-EVRP) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch04](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch04-Energy-and-Charging-Models)

## Why a taxonomy matters

"EVRP" is not one problem. A benchmark with nonlinear charging is not equivalent to one with a constant charging rate; a capacitated station adds a *concurrency* constraint; time windows add service feasibility; vehicle-to-grid introduces energy *export* and price-dependent decisions. Treating these as interchangeable produces results that cannot be compared. The repository therefore tags every dataset with capability metadata (`direct_fit`, `conditional_fit`, `candidate_direct`, `unsupported`, `not_applicable`) rather than forcing a single schema.

## The main problem families

```mermaid
mindmap
  root((EVRP))
    Energy model
      Distance-proportional
      Load-dependent
      Gradient and regeneration
    Charging model
      Full recharge
      Partial recharge
      Nonlinear charging
      Multiple technologies
      Capacitated stations
      Station energy differences
    Fleet
      Homogeneous
      Mixed electric and ICE
      Heterogeneous EV
    Network
      Single echelon
      Two echelon
      Backhauls
      Low emission zones
    Time and uncertainty
      Time windows
      Dynamic electricity prices
      Uncertain travel and service times
    Adjacent
      Electric dial-a-ride
      EV and drone routing
      Electric shuttle DARP
```

| Family | What changes | Key reference |
|---|---|---|
| **G-VRP / E-VRP** | range limit + refuelling stops | [[5]](https://doi.org/10.1016/j.tre.2011.08.001 "A Green Vehicle Routing Problem, Transportation Research Part E 48(1):100–114") |
| **E-CVRP** | capacity + battery, no windows; benchmark suite for CEC 2020 | [[13]](https://doi.org/10.1109/CEC48606.2020.9185753 "A Benchmark Test Suite for the Electric Capacitated Vehicle Routing Problem, IEEE CEC 2020") |
| **EVRPTW** | time windows + recharging time | [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520") |
| **Partial recharge** | choose *how much* to charge | [[8]](https://doi.org/10.1016/j.trc.2016.01.013 "Partial recharge strategies for the EVRPTW, Transportation Research Part C 65:111–127") |
| **Mixed fleet (EVRPTW-MF)** | electric and conventional vehicles together | [[7]](https://doi.org/10.1016/j.ejor.2015.01.049 "Routing a mixed fleet of electric and conventional vehicles, EJOR 245(1):81–99") |
| **Multiple technologies, partial recharge** | different charger speeds | [[12]](https://doi.org/10.1016/j.tre.2014.09.003 "A heuristic approach for the green VRP with multiple technologies and partial recharges, Transportation Research Part E 71:111–128") |
| **Nonlinear charging** | concave charging function | [[10]](https://doi.org/10.1016/j.trb.2017.02.004 "The electric vehicle routing problem with nonlinear charging function, Transportation Research Part B 103:87–110") |
| **Capacitated stations** | limited simultaneous charging → queues | [[11]](https://doi.org/10.1287/trsc.2021.1111 "The Electric Vehicle Routing Problem with Capacitated Charging Stations, Transportation Science 56(2):460–482") |
| **Two-echelon EVRP** | satellites between depot and customers | [[14]](https://doi.org/10.3390/app12031014 "Variable neighborhood search for the two-echelon electric vehicle routing problem with time windows, Applied Sciences 12(3):1014") [[16]](https://arxiv.org/abs/2412.06671 "Mathematical formulations and results regarding two-echelon electric vehicle routing problems (arXiv:2412.06671)") |
| **V2G / time-variant prices** | energy cost and discharge revenue | [[61]](https://doi.org/10.1016/j.trc.2021.103285 "Electric vehicle routing with charging/discharging under time-variant electricity prices, Transportation Research Part C 130:103285") |

Comprehensive surveys: [[18]](https://www.sciencedirect.com/science/article/pii/S0360835221005544 "The electric vehicle routing problem and its variations: a literature review, Computers & Industrial Engineering"), [[19]](https://doi.org/10.1016/j.rser.2021.111567 "Electric vehicle routing problem: a systematic review and a new comprehensive model with nonlinear energy recharging and consumption, Renewable & Sustainable Energy Reviews"), [[20]](https://doi.org/10.1080/21693277.2026.2728787 "A survey on the electric vehicle routing problem and its extensions: variants and algorithms").

## From problem family to dataset

The 15 curated collections map to families as follows. "Local" means raw files are present and parser-validated in the repository snapshot; the others are catalogued with acquisition instructions.

| ID | Collection | Family | Published instances | Licence evidence (as recorded) | Local |
|---|---|---|---:|---|:--:|
| EVRP-001 | Mavrovouniotis E-CVRP [[13]](https://doi.org/10.1109/CEC48606.2020.9185753 "A Benchmark Test Suite for the Electric Capacitated Vehicle Routing Problem, IEEE CEC 2020") [[34]](https://github.com/Mavrovouniotis/e-cvrp_benchmark_instances "e-cvrp_benchmark_instances (GitHub)") | E-CVRP, load-dependent | 24 | upstream terms to be checked | ✅ 17 |
| EVRP-002 | Schneider–Goeke EVRPTW [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520") [[35]](https://data.mendeley.com/datasets/h3mrm5dhxw/1 "Mendeley Data, doi:10.17632/h3mrm5dhxw.1") | EVRPTW | 92 | CC BY-NC 3.0 | ✅ 92 |
| EVRP-003 | Montoya nonlinear charging [[10]](https://doi.org/10.1016/j.trb.2017.02.004 "The electric vehicle routing problem with nonlinear charging function, Transportation Research Part B 103:87–110") [[25]](https://www.vrp-rep.org/ "The Vehicle Routing Problem Repository") | E-VRP-NL | 120 | VRP-REP listing; instance terms to check | — |
| EVRP-004 | Froger capacitated stations [[11]](https://doi.org/10.1287/trsc.2021.1111 "The Electric Vehicle Routing Problem with Capacitated Charging Stations, Transportation Science 56(2):460–482") [[23]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem "Implementation Challenge: Electric Vehicle Routing Problem (nonlinear charging, capacitated stations)") | E-VRP-NL-C | 240 (derived) | follows VRP-REP/DIMACS | — |
| EVRP-005 | Goeke–Schneider mixed fleet [[7]](https://doi.org/10.1016/j.ejor.2015.01.049 "Routing a mixed fleet of electric and conventional vehicles, EJOR 245(1):81–99") [[36]](https://data.mendeley.com/datasets/bd7rm5fw6k/1 "Mendeley Data, doi:10.17632/bd7rm5fw6k.1") | EVRPTW-MF | n/a | CC BY 4.0 | — |
| EVRP-006 | Felipe GVRP-MTPR [[12]](https://doi.org/10.1016/j.tre.2014.09.003 "A heuristic approach for the green VRP with multiple technologies and partial recharges, Transportation Research Part E 71:111–128") | multiple technologies | 41 | VRP-REP; to check | — |
| EVRP-007 | Akbay two-echelon [[15]](https://doi.org/10.1016/j.dib.2025.111470 "A dataset for two-echelon electric vehicle routing problems, Data in Brief 60:111470") [[42]](https://zenodo.org/records/14844216 "Zenodo record 14844216") | 2E-EVRP(TW) | 3000 | verify archive-level licence | — |
| EVRP-008 | V2G + dynamic pricing [[37]](https://data.mendeley.com/datasets/dmnhggw478/1 "Mendeley Data, doi:10.17632/dmnhggw478.1") | EVRPTW-V2G | n/a | CC BY 4.0 | — |
| EVRP-009 | Gradient-aware EVRPTW [[38]](https://data.mendeley.com/datasets/srfdbp2twv/1 "Mendeley Data, doi:10.17632/srfdbp2twv.1") | EVRPTW-GR | n/a | CC BY 4.0 | — |
| EVRP-010 | Station energy differences [[39]](https://data.mendeley.com/datasets/4ktbt29z5x/1 "Mendeley Data, doi:10.17632/4ktbt29z5x.1") | heterogeneous stations | n/a | CC BY 4.0 | — |
| EVRP-011 | EVRPBTW-USUT [[41]](https://datadryad.org/dataset/doi:10.5061/dryad.6hdr7srbv "Dryad, doi:10.5061/dryad.6hdr7srbv") | backhauls + uncertainty | 60 | Dryad terms to check | — |
| EVRP-012 | Mixed fleet + low-emission zones [[40]](https://data.mendeley.com/datasets/np452gmj7f/2 "Mendeley Data, doi:10.17632/np452gmj7f.2") | LEZ routing | n/a | CC BY 4.0 | — |
| EVRP-013 | eADARP [[43]](https://github.com/claudiabongiovanni/eADARP "The electric autonomous dial-a-ride problem — instances (GitHub)") | adjacent: dial-a-ride | n/a | to check | — |
| EVRP-014 | EV–drone [[44]](https://github.com/setyotw/EVDRP_instances "EVDRP_instances (GitHub, CC0-1.0)") | adjacent: EV + drone | 128 | repo states CC0-1.0 | — |
| EVRP-015 | EM-DARP shuttle [[45]](https://zenodo.org/records/23468137 "Zenodo record 23468137") | adjacent: demand-responsive | n/a | verify record | — |

> The DIMACS challenge illustrates *derived* benchmarks: 120 nonlinear-charging instances and 240 capacitated-station instances obtained by setting station capacity to one or two chargers [[23]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem "Implementation Challenge: Electric Vehicle Routing Problem (nonlinear charging, capacitated stations)"). Derived instances inherit the parent's terms, which is why the registry records a `parent` ([Ch15](Ch15-Ingestion-Framework-and-Roadmap)).

## Compatibility as capability metadata

```mermaid
flowchart TD
    I["Instance fields<br/>coords, demand, Q, windows, g, ..."] --> C{"Capability<br/>assessment"}
    C -->|"all fields present"| D["direct_fit"]
    C -->|"needs documented<br/>transformation"| E["conditional_fit"]
    C -->|"field absent"| F["unsupported"]
    D --> R["Run solver variant"]
    E --> T["Derived artifact<br/>with parent ID + seed"]
```

For instance EVRP-001 is marked `direct_fit` for E-CVRP/EVRP but `unsupported` for EVRPTW, dynamic price, nonlinear charging and heterogeneous fleet — because the files simply do not contain time windows, price curves or charging functions. The rule is: **never silently add** what the source did not define.

## In the lab

`compatibility.assess(record)` produces these tags per parsed instance and the custom workflow's *Problem variant* filter uses them. See [Ch07](Ch07-Data-Formats-and-Parsers) for the fields each parser extracts.

## Questions and answers

<details><summary><b>Q1. Can I run an EVRPTW solver on the E-CVRP files?</b></summary>

Only after a documented transformation — for example generating time windows. That creates a *derived instance* (new artifact with parent ID, parameters, seed and licence inheritance), not the original benchmark, and results must be reported as such.
</details>

<details><summary><b>Q2. Why are adjacent families (DARP, EV-drone) in the catalogue?</b></summary>

They share electric energy constraints and routing structure, and many methods transfer. They are tagged *adjacent* so they are never counted as freight EVRP.
</details>

<details><summary><b>Q3. Which family is closest to real fleet operations?</b></summary>

Real fleets combine several features — mixed fleets, load-dependent energy, nonlinear charging, station queues and prices. No single public benchmark has all of them; that is an open research gap ([Ch17](Ch17-Research-Directions)).
</details>

<details><summary><b>Q4. Why does the registry list 24 instances for EVRP-001 but only 17 are local?</b></summary>

The local 17-file archive is a historical snapshot; the current upstream listing has 24 `.evrp` files. The registry explicitly refuses to label the snapshot as the current listing.
</details>

## Further reading

[[18]](https://www.sciencedirect.com/science/article/pii/S0360835221005544 "The electric vehicle routing problem and its variations: a literature review, Computers & Industrial Engineering") · [[20]](https://doi.org/10.1080/21693277.2026.2728787 "A survey on the electric vehicle routing problem and its extensions: variants and algorithms") · [[23]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem "Implementation Challenge: Electric Vehicle Routing Problem (nonlinear charging, capacitated stations)") · [[26]](https://www.vrp-rep.org/resources.html "VRP-REP resources and instance specifications")

⬅️ [Ch02](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch02-From-TSP-to-EVRP) · ➡️ [Ch04](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch04-Energy-and-Charging-Models)
