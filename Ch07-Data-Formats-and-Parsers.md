# Ch07 · Data Formats, Parsers and Validation

⬅️ [Ch06](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch06-Benchmark-Landscape) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch08](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch08-Frameworks-and-Tools)

This chapter documents what the repository's code actually does: the two supported file formats, the record each parser produces, the validation rules, and the provenance chain attached to every instance.

## Package layout

```mermaid
classDiagram
    class parsers {
      +parse_evrp(path) dict
      +parse_solomon_evrptw(path) dict
      +validate_record(record) list
    }
    class compatibility {
      +assess(record) list
    }
    class registry {
      +load_registry() dict
    }
    class runner {
      +inspect_file(path)
      +attach_provenance(record, path, root, registry)
      +select_input_paths(root, sample)
      +main()
    }
    runner --> parsers
    runner --> compatibility
    runner --> registry
```

The `runner` module is the CLI behind all validation workflows (`python -m evrp_bench.runner --data data/raw --out reports …`). Acquisition lives separately in `scripts/acquire_dataset.py` (about 670 lines) so raw-file *ingestion* and semantic *parsing* stay decoupled.

## Format 1 — Mavrovouniotis `.evrp` (EVRP-001)

A TSPLIB-style text file. Header keys then sections. Real excerpt (`E-n22-k4.evrp`):

```text
Name: Mavrovouniotis Menelaou Instances Test: 1
COMMENT: Modification of E-n22-k4 instance. Modified by Mavrovouniotis Menelaou.
TYPE: EVRP
OPTIMAL_VALUE: 384.678035
VEHICLES: 4
DIMENSION: 22
STATIONS: 8
CAPACITY: 6000
ENERGY_CAPACITY: 94
ENERGY_CONSUMPTION: 1.20
EDGE_WEIGHT_FORMAT: EUC_2D
NODE_COORD_SECTION
1 145 215
2 151 264
...
```

`parse_evrp` reads headers (`:`-separated or whitespace-separated), the sections `NODE_COORD_SECTION`, `DEMAND_SECTION`, `STATION_COORD_SECTION` (or `STATIONS_COORD_SECTION`) and `DEPOT_SECTION`, without assuming node IDs are contiguous. Output fields include `vehicles`, `capacity`, `energy_capacity`, `energy_consumption`, `optimal_value_or_bound`, coordinates, demands, stations, depots and `customer_count = len(demands) − len(depots)`.

## Format 2 — Schneider/Goeke tabular EVRPTW (EVRP-002)

A Solomon-style table followed by a footer of parameters in `/value/` notation:

```text
StringID   Type  x     y     demand ReadyTime DueDate ServiceTime
D0         d     40.0  50.0  0.0    0.0       1236.0  0.0
S0         f     40.0  50.0  0.0    0.0       1236.0  0.0
S1         f     77.0  52.0  0.0    0.0       1236.0  0.0
...
C89        c     63.0  58.0  10.0   929.0     989.0   90.0

Q Vehicle fuel tank capacity /77.75/
C Vehicle load capacity /200.0/
r fuel consumption rate /1.0/
g inverse refueling rate /3.47/
v average Velocity /1.0/
```

Node types: `d` depot, `f` charging station, `c` customer. `parse_solomon_evrptw` extracts the table, then matches the footer with a regular expression and stores `battery_capacity_Q`, `vehicle_capacity_C`, `energy_consumption_rate_r`, `inverse_refueling_rate_g`, `average_velocity_v`, plus counts and the time-window horizon. The 92 files fall into families `c` (clustered), `r` (random) and `rc` (mixed) with small variants (5, 10, 15, 21 customers) and the 100-customer sets, following the Solomon VRPTW tradition [[3]](https://doi.org/10.1287/opre.35.2.254 "Algorithms for the VRP and scheduling problems with time window constraints, Operations Research 35(2):254–265") [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520").

## Validation rules

| Check | `.evrp` | tabular |
|---|:--:|:--:|
| coordinates / nodes present | ✅ | ✅ |
| depot present | ✅ | ✅ |
| customers present | via demands | ✅ |
| charging stations present | header vs parsed count | ✅ |
| required scalars (`CAPACITY`, `ENERGY_CAPACITY` / `Q,C,r,g,v`) | ✅ | ✅ |

### What these checks are *not*

They are **necessary structural conditions**, not feasibility proofs. Stronger semantic checks — **now implemented as `evrp_bench.semantic` in v0.5.0** ([Ch15](Ch15-Ingestion-Framework-and-Roadmap)) — are:

1. **Single-customer reachability.** Every customer $i$ must be reachable from the depot and return, possibly via a station:
$$
\exists f\in F'\cup\{0\}:\ h\,d_{0f}\le Q,\ \ h\,d_{fi}\le Q\ \ \text{(and symmetrically for return)}.
$$
2. **Demand vs capacity.** $q_i\le C\ \forall i$, and $\sum_i q_i\le m\,C$ when a fleet size $m$ is fixed.
3. **Time-window consistency.** $e_i\le l_i$ and $e_0+t_{0i}\le l_i$ (the customer can be reached before it closes).
4. **Geometry.** Non-negative, symmetric distances if the format claims `EUC_2D`.

Even if all of these hold, the instance may still have no feasible *solution*; only a solver or a feasibility procedure can establish that ([Ch14](Ch14-Limitations-and-Reality-Gap)).

## Provenance chain

`attach_provenance` maps each file path to a dataset and snapshot (`mavrovouniotis-upload/` → `EVRP-001`/`LOCAL-001`, `mendeley-evrptw/` → `EVRP-002`/`LOCAL-002`) and records dataset DOI, source URL, citation IDs and DOIs, and local path. Unmapped files are reported as `unmapped_local_file`. A SHA-256 manifest (`data/manifest.json`, per-folder `checksums.sha256`) pins file bytes.

```mermaid
flowchart LR
    F["file on disk"] --> P["parser record"]
    P --> V["validation status"]
    P --> C["compatibility tags"]
    F --> H["SHA-256 in manifest"]
    P --> R["provenance:<br/>dataset_id, snapshot_id,<br/>DOI, citation_ids"]
    V & C & R & H --> O["report: JSON, CSV, MD"]
```

## Reports

Every run writes `dataset_report.json`, `dataset_summary.csv` (columns include `name, format, dataset_id, dataset_doi, citation_ids, customer_count, station_count, vehicles, capacity, energy_capacity, battery_capacity_Q, vehicle_capacity_C, validation_status`), `dataset_report.md`, `runner_execution.log` and `source_registry_snapshot.json`.

## Questions and answers

<details><summary><b>Q1. Why two separate parsers instead of one schema?</b></summary>

The formats encode different problems (E-CVRP without windows vs EVRPTW with windows and a charging-rate footer). A canonical schema is a future phase; until then each source's semantics are preserved rather than normalised away.
</details>

<details><summary><b>Q2. How is the correct parser chosen?</b></summary>

`inspect_file` looks for `NODE_COORD_SECTION` or `TYPE: EVRP` markers; otherwise it falls back to the tabular parser. A new format needs its own detection rule — a limitation addressed in the framework design ([Ch15](Ch15-Ingestion-Framework-and-Roadmap)).
</details>

<details><summary><b>Q3. Can a file pass validation and still be wrong?</b></summary>

Yes. E.g. a customer whose demand exceeds $C$ or a time window that closes before reachability passes the current structural checks. Semantic checks above close that gap.
</details>

<details><summary><b>Q4. What does the station-count check protect against?</b></summary>

Truncated or hand-edited files: the `STATIONS` header must equal the number of parsed station rows when both exist.
</details>

## Further reading

[[52]](https://github.com/leonlan/VRPLIB "VRPLIB — Python reader/writer for VRP instance formats (GitHub)") (a Python reader for common VRP formats) · [[26]](https://www.vrp-rep.org/resources.html "VRP-REP resources and instance specifications") (instance specification) · [[28]](https://github.com/Mavrovouniotis/e-cvrp_benchmark_instances "e-cvrp_benchmark_instances (GitHub)")

⬅️ [Ch06](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch06-Benchmark-Landscape) · ➡️ [Ch08](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch08-Frameworks-and-Tools)
