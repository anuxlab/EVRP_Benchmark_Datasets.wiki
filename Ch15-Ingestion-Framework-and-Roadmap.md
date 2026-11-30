# Ch15 · A Unified Ingestion Framework and the Roadmap

⬅️ [Ch14](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch14-Limitations-and-Reality-Gap) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch16](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch16-Industry-Adoption)

> **Design goal.** Anyone should be able to *discover, pull, validate, cite and filter* instances from many EVRP (and neighbouring routing/location) collections through one interface — with provenance and licence information attached automatically.

Everything in this chapter is a **design blueprint** extending the existing `evrp_bench` package ([Ch07](Ch07-Data-Formats-and-Parsers)); code blocks are sketches, not yet released features.

## 1. What exists vs what is needed

| Capability | Today | Needed for "pull anything" |
|---|---|---|
| Registry of sources | ✅ JSON, 15 records | per-dataset *cards* with typed parameters |
| Acquisition | ✅ adapters + licence gates (script) | plugin interface, retries, resumable downloads |
| Parsing | ✅ 2 formats | pluggable parsers + canonical schema |
| Validation | ✅ structural | semantic rules, versioned rule sets |
| User access | workflows, files | Python API + CLI + lockfile |
| Reproducibility | manifests, checksums | snapshot releases with DOIs |

## 2. Architecture

```mermaid
flowchart TB
    subgraph Catalog["Catalogue layer"]
      CARD["Dataset cards (YAML)<br/>id, family, params, licence, DOI"]
      REG["Registry index (JSON)"]
    end
    subgraph Ingest["Ingestion layer"]
      AD["Source adapters<br/>mendeley, zenodo, dryad, github, vrprep"]
      GATE["Licence + safety gates"]
      STG["Ephemeral staging + SHA-256"]
    end
    subgraph Core["Instance layer"]
      PAR["Parser plugins"]
      CAN["Canonical model<br/>+ raw-file preservation"]
      VAL["Validator rule sets"]
    end
    subgraph Access["Access layer"]
      API["Python API: evrp.load()"]
      CLI["CLI: evrp pull / list / validate"]
      LOCK["evrp.lock"]
      EXP["Exporters: VRPLIB, JSON, CSV"]
    end
    CARD --> AD --> GATE --> STG --> PAR --> CAN --> VAL
    REG --> API
    VAL --> API
    API --> EXP
    CLI --> API
    API --> LOCK
```

## 3. Dataset card — one file per source

```yaml
# cards/EVRP-002.yaml
id: EVRP-002
name: Schneider–Goeke EVRPTW
family: evrptw
formulation:
  energy: distance_proportional
  charging: linear_full
  time_windows: true
  fleet: homogeneous
  station_capacity: unlimited
parameters:                  # typed, queryable
  customers: [5, 10, 15, 21, 100]
  stations: {min: 2, max: 21}
  distributions: [c, r, rc]
source:
  adapter: mendeley
  record: "10.17632/h3mrm5dhxw.1"
licence: {spdx: CC-BY-NC-3.0, gate: verified, redistribute: true, commercial: review}
citations: [schneider2014evrptw]
parser: schneider_tabular
checksum_policy: sha256
```

Cards turn "dataset knowledge" into data: the CLI, docs and workflow choice lists can all be *generated* from cards — which also fixes the static dispatch-list limitation ([Ch14](Ch14-Limitations-and-Reality-Gap)).

## 4. Adapter interface

```python
class SourceAdapter(Protocol):
    name: str
    def resolve(self, card: Card) -> list[RemoteFile]: ...        # list files + versions
    def fetch(self, f: RemoteFile, dest: Path) -> Fetched: ...    # download with retry/backoff
    def licence(self, card: Card) -> LicenceDecision: ...         # verified | manual_review

ADAPTERS = {"mendeley": MendeleyAdapter, "zenodo": ZenodoAdapter,
            "github": GitHubAdapter, "dryad": DryadAdapter, "vrprep": VrpRepAdapter}
```

Engineering requirements recorded in the roadmap: pagination, retry with exponential backoff, resumable downloads, API-version checks, archive-traversal protection, MIME/content checks, deterministic checksums.

## 5. Canonical instance model (raw files always preserved)

```python
@dataclass(frozen=True)
class Instance:
    id: str                      # e.g. "EVRP-002/c101_21"
    dataset: str; family: str; sha256: str
    nodes: Nodes                 # depot, customers, stations (typed arrays)
    vehicle: Vehicle             # Q, C, consumption, charging model, speed
    time_windows: Optional[TimeWindows]
    extras: dict                 # source-specific fields, never dropped
    provenance: Provenance       # source URL, DOI, retrieved_at, citations
```

Rules: units are explicit; missing ≠ zero (use `None`); nothing is invented — if a source lacks windows, `time_windows is None` and `unsupported` is recorded ([Ch03](Ch03-EVRP-Variants-and-Taxonomy)).

## 6. Using it — the target user experience

```python
import evrp

evrp.list(family="evrptw", customers=(10, 100))           # discover by parameters
inst = evrp.load("EVRP-002/c101_21")                        # download+verify on demand
print(inst.provenance.cite())                               # BibTeX with DOI
for i in evrp.iter(family="e-cvrp", max_instances=5):       # filtered streaming
    solve(i)                                                 # your solver
evrp.export(inst, format="vrplib", path="c101_21.vrp")      # interop
```

```text
$ evrp list --family nonlinear-charging
$ evrp pull EVRP-004 --licence-ok          # refuses manual_review sources
$ evrp validate --level semantic data/
$ evrp lock > evrp.lock                      # pin ids + sha256 for a paper
```

`evrp.lock` freezes dataset IDs, versions and checksums so a paper can state *exactly* which corpus it used — answering "can another researcher reproduce the same snapshot?".

## 7. Adding a dataset — checklist

1. Write the card (family, parameters, licence, citations).
2. Reuse or add an adapter; run acquisition in staging.
3. Record SHA-256 and file inventory; compare to the source description.
4. Add/choose a parser; add unit tests with 2–3 real files.
5. Run validation at structural then semantic level.
6. Open a PR with the validation report attached; reviewer checks licence.
7. Merge → registry, manifest and counts update **together**.

A dataset is "integrated" only after all seven; "if redistribution rights are unclear, the correct state is licensing review — not integrated".

## 8. Roadmap

```mermaid
gantt
    dateFormat  YYYY-MM-DD
    title  Phased roadmap (relative ordering; dates are indicative)
    axisFormat %b
    section Foundation
    Phase I Close acquisition loop        :a1, 2026-12-01, 45d
    Phase II Expand sources and formats   :a2, after a1, 90d
    section Science
    Phase III Canonical schema and semantic validation :a3, after a1, 90d
    Phase IV Derived-instance governance  :a4, after a3, 45d
    section Solvers
    Phase V Solver and solution checker   :a5, after a3, 90d
    Phase VI Experimental reproducibility :a6, after a5, 60d
    section Release
    Phase VII Versioned releases and DOI  :a7, after a6, 45d
    Phase VIII Realistic operational variants :a8, after a7, 120d
```

| Phase | Outcome | Exit criterion |
|---|---|---|
| **I** Close acquisition loop | verified latest runs; Mendeley client-credential exchange fixed and live-tested; one acquisition per dataset | logs + artifacts inspected, licence review done, PRs merged |
| **II** Expand coverage | remaining 13 collections where feasible; link-only where redistribution is not allowed | catalogue vs acquired vs validated counts reported separately |
| **III** Canonical schema | typed entities for depot, customers, stations, arcs, energy, windows, charging curves, prices | schema versions + migration tests |
| **IV** Derived-instance governance | each derived artifact has parent ID, code version, parameters, seed, licence inheritance | no silently added fields |
| **V** Solver + solution layer | adapters for exact/heuristic/learning solvers; route feasibility checker | gap, runtime, feasibility recorded |
| **VI** Reproducibility | immutable run manifests (commit, dataset release, checksum, solver version, seed, environment, time limit) | repeated runs with statistics |
| **VII** Release | versioned corpus, data paper, citation metadata, DOI | compatibility matrix + CLI |
| **VIII** Realism | traffic, temperature, degradation, outages, queueing, tariffs, V2G | each added only with explicit provenance |

## 9. Acceptance gates

- **New dataset:** source and release identified; licence recorded; safe acquisition; checksums; inventory matches; correct parser passes; semantic checks pass; report retained; reviewed PR merged.
- **Derived dataset:** additionally parent IDs + checksums, transformation code, parameters, seed, assumptions, unit mappings, and a statement of whether the original problem is preserved.
- **Solver result "benchmark-comparable":** instance checksum, formulation, objective, feasibility checker, solver+environment, parameters, seed, stopping rule and result provenance all recorded.

## Questions and answers

<details><summary><b>Q1. Why YAML cards instead of extending the JSON registry?</b></summary>

Cards are human-reviewable in PRs, validated by schema, and can be one-file-per-dataset to avoid merge conflicts; the JSON registry becomes a generated index.
</details>

<details><summary><b>Q2. How does this scale beyond EVRP?</b></summary>

The same card/adapter/parser contract applies to CVRPLIB-style CVRP sets [[27]](http://vrp.galgos.inf.puc-rio.br/ "CVRPLIB — benchmark instances for the CVRP (Uchoa et al.)") [[4]](https://doi.org/10.1016/j.ejor.2016.08.012 "New benchmark instances for the Capacitated Vehicle Routing Problem, EJOR 257(3):845–858"), VRP-REP [[25]](https://www.vrp-rep.org/ "The Vehicle Routing Problem Repository"), facility-location libraries and the Amazon routing data [[40]](https://doi.org/10.1287/trsc.2022.1173 "2021 Amazon Last Mile Routing Research Challenge: Data Set, Transportation Science 58(1):8–11"). Only parsers and validators are domain-specific.
</details>

<details><summary><b>Q3. What about datasets we may not redistribute?</b></summary>

Publish the card and a deterministic *fetch recipe*; `evrp pull` downloads from the original host on the user's machine, so the repository never stores the files.
</details>

<details><summary><b>Q4. How would solver benchmarking plug in?</b></summary>

A `SolverAdapter` takes an `Instance` and returns a `Solution`; a checker validates battery, load, windows; results are stored with an immutable run manifest ([Ch19](Ch19-Research-Methodology)). Candidate engines: [[45]](https://doi.org/10.1287/ijoc.2023.0055 "PyVRP: a high-performance VRP solver package, INFORMS Journal on Computing 36(4):943–955") [[47]](https://developers.google.com/optimization/routing "Routing library documentation") [[44]](https://github.com/vidalt/HGS-CVRP "HGS-CVRP open-source implementation (GitHub)").
</details>

## Further reading

[[52]](https://github.com/leonlan/VRPLIB "VRPLIB — Python reader/writer for VRP instance formats (GitHub)") · [[26]](https://www.vrp-rep.org/resources.html "VRP-REP resources and instance specifications") · [[23]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem "Implementation Challenge: Electric Vehicle Routing Problem (nonlinear charging, capacitated stations)") · [[45]](https://doi.org/10.1287/ijoc.2023.0055 "PyVRP: a high-performance VRP solver package, INFORMS Journal on Computing 36(4):943–955")

⬅️ [Ch14](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch14-Limitations-and-Reality-Gap) · ➡️ [Ch16](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch16-Industry-Adoption)
