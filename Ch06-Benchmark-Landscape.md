# Ch06 · Benchmark Landscape and Dataset Catalogue

⬅️ [Ch05](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch05-Solution-Methods) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch07](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch07-Data-Formats-and-Parsers)

## Where EVRP benchmarks come from

```mermaid
flowchart LR
    subgraph Hosts["Hosting platforms"]
      M["Mendeley Data"]
      V["VRP-REP"]
      D["DIMACS"]
      Z["Zenodo"]
      R["Dryad"]
      G["GitHub"]
    end
    subgraph Fam["Benchmark families"]
      F1["E-CVRP"]
      F2["EVRPTW"]
      F3["Nonlinear charging +<br/>capacitated stations"]
      F4["Two-echelon"]
      F5["V2G / gradient / LEZ"]
      F6["Adjacent: DARP, drone"]
    end
    G --> F1
    M --> F2
    M --> F5
    V --> F3
    D --> F3
    Z --> F4
    R --> F5
    G --> F6
    Z --> F6
```

Each host has its own API, versioning and licensing behaviour — the reason the acquisition framework uses **source-specific adapters** ([Ch15](Ch15-Ingestion-Framework-and-Roadmap)).

## Core EVRP collections (the catalogue)

| ID | Collection | Cited source | Notes |
|---|---|---|---|
| EVRP-001 | E-CVRP benchmark, 24 upstream instances; 17 local | [[13]](https://doi.org/10.1109/CEC48606.2020.9185753 "A Benchmark Test Suite for the Electric Capacitated Vehicle Routing Problem, IEEE CEC 2020") [[34]](https://github.com/Mavrovouniotis/e-cvrp_benchmark_instances "e-cvrp_benchmark_instances (GitHub)") | CEC 2020 competition-style suite; cite the paper |
| EVRP-002 | EVRPTW, 92 instances | [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520") [[35]](https://data.mendeley.com/datasets/h3mrm5dhxw/1 "Mendeley Data, doi:10.17632/h3mrm5dhxw.1") | families `c`, `r`, `rc` with 5/10/15/21-customer and 100-customer variants |
| EVRP-003/004 | Nonlinear charging (120) and capacitated stations (240) | [[10]](https://doi.org/10.1016/j.trb.2017.02.004 "The electric vehicle routing problem with nonlinear charging function, Transportation Research Part B 103:87–110") [[11]](https://doi.org/10.1287/trsc.2021.1111 "The Electric Vehicle Routing Problem with Capacitated Charging Stations, Transportation Science 56(2):460–482") [[23]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem "Implementation Challenge: Electric Vehicle Routing Problem (nonlinear charging, capacitated stations)") | derived-instance relationship |
| EVRP-005 | Mixed fleet EVRPTW-MF | [[7]](https://doi.org/10.1016/j.ejor.2015.01.049 "Routing a mixed fleet of electric and conventional vehicles, EJOR 245(1):81–99") [[36]](https://data.mendeley.com/datasets/bd7rm5fw6k/1 "Mendeley Data, doi:10.17632/bd7rm5fw6k.1") | CC BY 4.0 |
| EVRP-006 | Multiple technologies, partial recharges (41) | [[12]](https://doi.org/10.1016/j.tre.2014.09.003 "A heuristic approach for the green VRP with multiple technologies and partial recharges, Transportation Research Part E 71:111–128") | VRP-REP |
| EVRP-007 | Two-echelon expanded (≈3000) | [[15]](https://doi.org/10.1016/j.dib.2025.111470 "A dataset for two-echelon electric vehicle routing problems, Data in Brief 60:111470") [[42]](https://zenodo.org/records/14844216 "Zenodo record 14844216") | data article + Zenodo |
| EVRP-008…010 | V2G+pricing, gradient, station energy differences | [[37]](https://data.mendeley.com/datasets/dmnhggw478/1 "Mendeley Data, doi:10.17632/dmnhggw478.1") [[38]](https://data.mendeley.com/datasets/srfdbp2twv/1 "Mendeley Data, doi:10.17632/srfdbp2twv.1") [[39]](https://data.mendeley.com/datasets/4ktbt29z5x/1 "Mendeley Data, doi:10.17632/4ktbt29z5x.1") | Mendeley, CC BY 4.0 |
| EVRP-011 | Backhauls + uncertainty (60) | [[41]](https://datadryad.org/dataset/doi:10.5061/dryad.6hdr7srbv "Dryad, doi:10.5061/dryad.6hdr7srbv") | Dryad |
| EVRP-012 | Mixed fleet with low-emission zones | [[40]](https://data.mendeley.com/datasets/np452gmj7f/2 "Mendeley Data, doi:10.17632/np452gmj7f.2") | Mendeley |
| EVRP-013…015 | eADARP, EV–drone, EM-DARP shuttle | [[43]](https://github.com/claudiabongiovanni/eADARP "The electric autonomous dial-a-ride problem — instances (GitHub)") [[44]](https://github.com/setyotw/EVDRP_instances "EVDRP_instances (GitHub, CC0-1.0)") [[45]](https://zenodo.org/records/23468137 "Zenodo record 23468137") | adjacent families |

Recent additions beyond this catalogue include an EVRPTW dataset with heterogeneous charging-station attributes [[21]](https://www.mdpi.com/2306-5729/11/4/83 "Electric Vehicle Routing with Time Windows and Heterogeneous Charging-Station Attribute Dataset, Data 11(4):83") — a candidate for EVRP-016.

## The VRP-REP pool — many problem variants, stored by variant

VRP-REP is a community repository of routing instances in a common XML format; it organises its content by **problem variant**, **dataset** and **reference** [[30]](https://www.vrp-rep.org/variants.html "VRP-REP — problem variants") [[31]](https://www.vrp-rep.org/datasets.html "VRP-REP — datasets") [[32]](https://www.vrp-rep.org/references.html "VRP-REP — references"). The instance specification (version 0.5.0, January 2016) describes a `network` of `nodes`, a `fleet` of `vehicle_profile` elements and a list of `requests` [[29]](https://www.vrp-rep.org/schemas/download/vrp-rep-instance-specification-0.5.0.xsd "VRP-REP instance specification 0.5.0 (XSD)") [[27]](https://github.com/VRP-REP/VRPREPModel "VRPREPModel — XML schema files for VRP-REP instances (GitHub)"). The project reads that format with `evrp_bench.vrprep` and stores everything it harvests **grouped by variant**:

```text
data/raw/vrp-rep/<VARIANT>/<vrprep-id>_<dataset-slug>/<instance>.xml
data/raw/vrp-rep/<VARIANT>/<vrprep-id>_<dataset-slug>/SOURCE.json      # URL, archive SHA-256, licence text, references
instance id : VRPREP/<VARIANT>/<vrprep-id>/<stem>      e.g. VRPREP/VRPTW/2014-0005/C101
```

A dataset belonging to several variants is stored once (under its first) and listed under all of them in the catalogue, so `evrp by-variant CVRP` finds it either way.

```mermaid
flowchart LR
    S["VRP-REP site<br/>variants, datasets, references"] -->|"discover"| C["data/vrprep/catalogue.json"]
    C -->|"plan / download<br/>(licence gate)"| ST["staging"]
    ST -->|"safe extract + XML validation"| R["data/raw/vrp-rep/VARIANT/id_slug/"]
    R --> I["evrp variants / by-variant / vrprep instances"]
    R --> L["evrp.lock.json (SHA-256)"]
```

**Offline seed.** Before the first harvest, the repository ships a *seed catalogue* of 65 datasets and variant labels taken from the overview table of the VRP-REP translator project [[28]](https://github.com/VRP-REP/translator "VRP-REP translator — overview of datasets and variants translated to the unified format (GitHub)"). It shows which variants the ecosystem covers; it is **not** the live VRP-REP catalogue and has no download URLs:

| Variant code | Meaning | Seed datasets | Seed instances |
|---|---|---:|---:|
| `CVRP` | Capacitated vehicle routing problem | 30 | 334 |
| `CVRPPDTW` | Capacitated VRP with pickup and delivery and time windows | 9 | 572 |
| `CVRPTW` | Capacitated VRP with time windows | 5 | 524 |
| `DCVRP` | Distance-constrained capacitated VRP | 4 | 21 |
| `DVRP` | Dynamic vehicle routing problem | 3 | 658 |
| `MC-VRP` | Multi-compartment VRP | 2 | 40 |
| `MC-VRPSD` | Multi-compartment VRP with stochastic demands | 1 | 180 |
| `MDVRP` | Multi-depot VRP | 2 | 34 |
| `MDVRPTW` | Multi-depot VRP with time windows | 1 | 20 |
| `PVRP` | Periodic VRP | 1 | 42 |
| `PVRPTW` | Periodic VRP with time windows | 1 | 20 |
| `STTRPSD` | — | 1 | 32 |
| `TTRP` | Truck and trailer routing problem | 2 | 57 |
| `VRPSD` | VRP with stochastic demands | 2 | 200 |
| `VRPSD-DC` | — | 1 | 39 |

After `discover` the live catalogue replaces the seed. Licences are recorded per dataset; only open licences (CC0, public domain, CC BY, CC BY-SA) are committed automatically ([licensing rules](#licensing-and-citation-rules)).

## Neighbouring routing benchmarks worth knowing

| Benchmark | Why it matters | Source |
|---|---|---|
| Solomon VRPTW | the time-window template that EVRPTW instances extend | [[3]](https://doi.org/10.1287/opre.35.2.254 "Algorithms for the VRP and scheduling problems with time window constraints, Operations Research 35(2):254–265") |
| CVRPLIB (Uchoa et al., 'X' set) | the modern CVRP reference set; the `X-n…` instances in EVRP-001 follow its naming | [[4]](https://doi.org/10.1016/j.ejor.2016.08.012 "New benchmark instances for the Capacitated Vehicle Routing Problem, EJOR 257(3):845–858") [[33]](http://vrp.galgos.inf.puc-rio.br/ "CVRPLIB — benchmark instances for the CVRP (Uchoa et al.)") |
| DIMACS VRP challenge | standardised protocol for competitions | [[24]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing "Implementation Challenge: Vehicle Routing") |
| VRP-REP | community repository with a common instance specification | [[25]](https://www.vrp-rep.org/ "The Vehicle Routing Problem Repository") [[26]](https://www.vrp-rep.org/resources.html "VRP-REP resources and instance specifications") |
| Amazon Last-Mile Routing dataset | **real** operational routes: 9,184 historical routes in five US metro areas, CC BY-NC 4.0 | [[46]](https://doi.org/10.1287/trsc.2022.1173 "2021 Amazon Last Mile Routing Research Challenge: Data Set, Transportation Science 58(1):8–11") [[47]](https://aws.amazon.com/marketplace/pp/prodview-qnfsx6ndyocck "2021 Amazon Last Mile Routing Research Challenge Dataset (9,184 routes; CC BY-NC 4.0)") |

The Amazon dataset is notable because it is "the first large and publicly available dataset to include instances based on real-world operational routing data" [[47]](https://aws.amazon.com/marketplace/pp/prodview-qnfsx6ndyocck "2021 Amazon Last Mile Routing Research Challenge Dataset (9,184 routes; CC BY-NC 4.0)"). A study of its tours found drivers' routes were on average 12.9 % longer than the computed optimal tours — a reminder that real routes encode constraints a travel-time objective does not capture [[98]](https://arxiv.org/abs/2112.15192 "Constrained local search for last-mile routing (arXiv:2112.15192)"). It is not an EVRP dataset, but it is the best public reality check for routing models.

## Licensing and citation rules

1. **Public ≠ redistributable.** Each dataset needs its own licence decision. Only sources whose licence is explicitly verified (e.g. CC BY 4.0, CC0) may be committed automatically after validation; unclear cases stay as runner artifacts and open a *licensing-review* issue.
2. **Cite both** the dataset record and the associated paper. The registry stores both (e.g. `related_citation_ids`).
3. **Non-commercial terms propagate.** EVRP-002 is recorded as CC BY-NC 3.0; downstream commercial use needs review.
4. **Pin the version.** Use DOI/version or a commit hash, not "latest".

## The state of acquisition

![Corpus status](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-corpus-status.png)
*Figure 6.1 — Published vs locally validated instance counts (log scale). Original; from the registry.*

Acquisition status per dataset is kept in `data/acquisition_status.csv`; the adapter for each source and its licence gate are in `acquisition/sources.json`. Of 13 catalogue-only collections, 6 are marked `verified` (CC BY 4.0 / CC0) and automatically eligible after validation; 7 are `manual_review`.

```mermaid
pie showData
    title "13 catalogue-only collections by licence gate"
    "verified (auto-eligible)" : 6
    "manual_review" : 7
```

## Questions and answers

<details><summary><b>Q1. Which benchmark should I use for my EVRP algorithm paper?</b></summary>

Match formulation first. For E-CVRP with load-dependent energy use [[13]](https://doi.org/10.1109/CEC48606.2020.9185753 "A Benchmark Test Suite for the Electric Capacitated Vehicle Routing Problem, IEEE CEC 2020"); for EVRPTW with linear charging use [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520"); for nonlinear charging or capacitated stations use the DIMACS-derived sets [[10]](https://doi.org/10.1016/j.trb.2017.02.004 "The electric vehicle routing problem with nonlinear charging function, Transportation Research Part B 103:87–110") [[11]](https://doi.org/10.1287/trsc.2021.1111 "The Electric Vehicle Routing Problem with Capacitated Charging Stations, Transportation Science 56(2):460–482") [[23]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem "Implementation Challenge: Electric Vehicle Routing Problem (nonlinear charging, capacitated stations)"). Report instance checksums and versions.
</details>

<details><summary><b>Q2. Are the "X" instances in EVRP-001 the same as CVRPLIB X instances?</b></summary>

They follow the same naming scheme (`X-n<customers>-k<vehicles>`) and are *modifications* with energy data added; they are not CVRPLIB files. See the dataset README for the exact relationship and the E-n22-k4 comment line ("Modification of E-n22-k4 instance").
</details>

<details><summary><b>Q3. Why is the 6-verified / 7-manual split important?</b></summary>

It determines automation: verified sources can progress to a pull request after validation; manual-review sources must have a human decide on redistribution.
</details>

<details><summary><b>Q5. How do I list datasets by problem variant?</b></summary>

`evrp variants --local` shows every variant code with counts per pool; `evrp by-variant VRPTW` lists local instances; in Python use `list_variants()` and `list_by_variant("VRPTW")`. Aliases such as `EVRPTW` → `E-VRPTW` are applied.
</details>

<details><summary><b>Q4. Does the Amazon dataset contain electric-vehicle data?</b></summary>

It contains route-, stop- and package-level features of historical delivery routes [[47]](https://aws.amazon.com/marketplace/pp/prodview-qnfsx6ndyocck "2021 Amazon Last Mile Routing Research Challenge Dataset (9,184 routes; CC BY-NC 4.0)"), not battery or charging data. It is useful for validating routing realism, not energy modelling.
</details>

## Further reading

[[18]](https://www.sciencedirect.com/science/article/pii/S0360835221005544 "The electric vehicle routing problem and its variations: a literature review, Computers & Industrial Engineering") · [[26]](https://www.vrp-rep.org/resources.html "VRP-REP resources and instance specifications") · [[23]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem "Implementation Challenge: Electric Vehicle Routing Problem (nonlinear charging, capacitated stations)") · [[46]](https://doi.org/10.1287/trsc.2022.1173 "2021 Amazon Last Mile Routing Research Challenge: Data Set, Transportation Science 58(1):8–11")

⬅️ [Ch05](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch05-Solution-Methods) · ➡️ [Ch07](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch07-Data-Formats-and-Parsers)
