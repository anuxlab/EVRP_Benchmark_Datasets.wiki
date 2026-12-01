# Ch15 · A Unified Ingestion Framework and the Roadmap

⬅️ [Ch14](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch14-Limitations-and-Reality-Gap) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch16](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch16-Industry-Adoption)

> **Design goal.** Anyone should be able to *discover, pull, validate, cite and filter* instances from many EVRP (and neighbouring routing/location) collections through one interface — with provenance and licence information attached automatically.

The access layer described in sections 2–6 is **implemented in repository version 0.5.0** (`evrp_bench.loader`, `semantic`, `cards`, `lock`, `export`, `cli`; see `docs/FRAMEWORK.md`). Adapter plug-ins (section 4), a canonical schema for *all* families (section 5) and solver adapters remain **design blueprints**.

## 1. What exists vs what is needed

| Capability | Today | Needed for "pull anything" |
|---|---|---|
| Registry of sources | ✅ JSON, 15 records + ✅ generated dataset cards (v0.5.0) | typed parameters for the 13 catalogue-only sets |
| Acquisition | ✅ adapters + licence gates (script) | plugin interface, retries, resumable downloads |
| Parsing | ✅ 2 formats | pluggable parsers + canonical schema |
| Validation | ✅ structural + ✅ semantic necessary conditions (v0.5.0) | nonlinear-charging, feasibility checkers |
| User access | ✅ Python API + `evrp` CLI + lockfile (v0.5.0) | parsers for more formats |
| Reproducibility | ✅ manifests, checksums, `evrp.lock.json` | snapshot releases with DOIs |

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

## 3. Dataset card — one file per source (implemented)

Cards live in `data/cards/EVRP-*.json`, are **generated** from the registry and `acquisition/sources.json` (`evrp cards --write`) and checked for drift in CI (`evrp cards --check`). Real excerpt:

```json
{
  "card_version": 1,
  "id": "EVRP-002",
  "name": "Schneider-Goeke E-VRPTW instances",
  "problem_families": ["E-VRPTW", "E-CVRPTW"],
  "source": {"adapter": null, "version": "Version 1 (2019)",
             "url": "https://data.mendeley.com/datasets/h3mrm5dhxw/1", "destination": "data/raw/mendeley-evrptw"},
  "doi": "10.17632/h3mrm5dhxw.1",
  "published_instances": 92,
  "compatibility": {"EVRPTW": "direct_fit", "EVRP": "conditional_fit (relax time windows)", "E-CVRP": "direct_fit"},
  "licence": {"text": "CC BY-NC 3.0", "gate": "local_snapshot", "redistribute": null},
  "citations": [{"id": "P01", "doi": "10.1287/trsc.2013.0490", "year": 2014}],
  "parser": "schneider_evrptw_tabular",
  "local": {"status": "locally_ingested_and_parser_validated", "instances": 92}
}
```

Cards contain only what the registry and source records state — nothing is inferred. (The project uses JSON rather than YAML so the package keeps **zero runtime dependencies**.) Because cards are data, the CLI and docs can be generated from them, which is the route to fixing the static dispatch-list limitation ([Ch14](Ch14-Limitations-and-Reality-Gap)).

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

## 6. Using it (implemented in v0.5.0)

```python
import evrp_bench as evrp

evrp.list_instances(dataset="EVRP-002", customers=(10, 100), time_windows=True)   # discover by parameters
inst = evrp.load("EVRP-002/c101C10")                                              # canonical Instance
evrp.check_instance(inst)["status"]                                               # semantic necessary conditions
for i in evrp.iter_instances(dataset="EVRP-001", max_instances=5): ...            # filtered streaming
print(evrp.bibtex_for(inst))                                                      # dataset + paper BibTeX
```

```text
$ evrp datasets                                   # cards: licence gate, local count, DOI
$ evrp list --dataset EVRP-002 --customers 10:100 --time-windows
$ evrp validate --semantic                        # whole local corpus
$ evrp lock -o evrp.lock.json && evrp verify evrp.lock.json
$ evrp export EVRP-001/E-n22-k4 --format vrplib   # CVRP relaxation, labelled as such
$ evrp pull EVRP-003                              # refuses manual_review sources
```

`evrp pull` **plans** an acquisition (licence gate, adapter, workflow command); downloading still happens in the licence-gated acquisition workflow. `evrp.lock.json` freezes instance IDs and SHA-256 so a paper states *exactly* which corpus it used — answering "can another researcher reproduce the same snapshot?".

### Pulling by problem variant (v0.6.0)

```text
$ evrp variants --local                       # variant codes with local data, per pool
$ evrp by-variant E-VRPTW                     # EVRP corpus + VRP-REP in one list
$ evrp vrprep datasets --variant CVRP         # catalogued VRP-REP datasets
$ evrp vrprep instances --variant VRPTW --time-windows --valid-only
```

The VRP-REP pool is filled by the *VRP-REP bulk acquisition* workflow (`discover` → `plan` → `download`, in batches, licence-gated) — see [Ch06](Ch06-Benchmark-Landscape).

### The semantic checks

For each instance, `check_instance` tests necessary conditions: demand $\le C$; time windows well-formed and reachable; and an **exact single-customer energy test** — build the graph on $\{\text{depot}\}\cup F$ with an edge when $h\,d\le Q$, take the depot's connected component $K$, and require $a,b\in K$ with

$$
h\,\big(d(a,i)+d(i,b)\big)\;\le\;Q .
$$

All 109 local instances pass with no warnings. That is a statement about necessary conditions only ([Ch14](Ch14-Limitations-and-Reality-Gap)).

## 7. Adding a dataset — checklist

1. Write the card (family, parameters, licence, citations).
2. Reuse or add an adapter; run acquisition in staging.
3. Record SHA-256 and file inventory; compare to the source description.
4. Add/choose a parser; add unit tests with 2–3 real files.
5. Run validation at structural then semantic level.
6. Open a PR with the validation report attached; reviewer checks licence.
7. Merge → registry, manifest and counts update **together**.

A dataset is "integrated" only after all seven (`docs/FRAMEWORK.md` lists the code touch-points); "if redistribution rights are unclear, the correct state is licensing review — not integrated".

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

The same card/adapter/parser contract applies to CVRPLIB-style CVRP sets [[33]](http://vrp.galgos.inf.puc-rio.br/ "CVRPLIB — benchmark instances for the CVRP (Uchoa et al.)") [[4]](https://doi.org/10.1016/j.ejor.2016.08.012 "New benchmark instances for the Capacitated Vehicle Routing Problem, EJOR 257(3):845–858"), VRP-REP [[25]](https://www.vrp-rep.org/ "The Vehicle Routing Problem Repository"), facility-location libraries and the Amazon routing data [[46]](https://doi.org/10.1287/trsc.2022.1173 "2021 Amazon Last Mile Routing Research Challenge: Data Set, Transportation Science 58(1):8–11"). Only parsers and validators are domain-specific.
</details>

<details><summary><b>Q3. What about datasets we may not redistribute?</b></summary>

Publish the card and a deterministic *fetch recipe*; `evrp pull` downloads from the original host on the user's machine, so the repository never stores the files.
</details>

<details><summary><b>Q4. How would solver benchmarking plug in?</b></summary>

A `SolverAdapter` takes an `Instance` and returns a `Solution`; a checker validates battery, load, windows; results are stored with an immutable run manifest ([Ch19](Ch19-Research-Methodology)). Candidate engines: [[51]](https://doi.org/10.1287/ijoc.2023.0055 "PyVRP: a high-performance VRP solver package, INFORMS Journal on Computing 36(4):943–955") [[53]](https://developers.google.com/optimization/routing "Routing library documentation") [[50]](https://github.com/vidalt/HGS-CVRP "HGS-CVRP open-source implementation (GitHub)").
</details>

## Further reading

[[58]](https://github.com/leonlan/VRPLIB "VRPLIB — Python reader/writer for VRP instance formats (GitHub)") · [[26]](https://www.vrp-rep.org/resources.html "VRP-REP resources and instance specifications") · [[23]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem "Implementation Challenge: Electric Vehicle Routing Problem (nonlinear charging, capacitated stations)") · [[51]](https://doi.org/10.1287/ijoc.2023.0055 "PyVRP: a high-performance VRP solver package, INFORMS Journal on Computing 36(4):943–955")

⬅️ [Ch14](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch14-Limitations-and-Reality-Gap) · ➡️ [Ch16](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch16-Industry-Adoption)
