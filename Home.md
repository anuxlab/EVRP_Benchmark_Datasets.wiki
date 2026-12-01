<div align="center">

# ⚡ EVRP Knowledge Base

### Electric Vehicle Routing · Benchmark Datasets · Facility Location · Reproducible Simulation

*A research wiki for the **EVRP Benchmark Datasets** project — from the mathematics of routing with batteries to a CI-based ingestion lab and the industries that apply it.*

</div>

---

## 🎯 What this wiki is

Electric fleets turn routing into a joint problem of **paths, energy, charging and location**. Research on it is scattered across many benchmark repositories, file formats, licences and problem variants. This wiki is both a **learning resource** and a **research reference**: it explains the domain, catalogues the benchmarks, compares the tools, derives the mathematics, documents an experiment in reproducible dataset ingestion on free GitHub Actions runners, and maps research to real industrial practice. The project itself lives at the [repository](https://github.com/anuxlab/EVRP_Benchmark_Datasets) [[104]](https://github.com/anuxlab/EVRP_Benchmark_Datasets "anuxlab/EVRP_Benchmark_Datasets").

![Lifecycle](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-lifecycle.png)

## 📊 At a glance

| | |
|---|---|
| **Curated source collections** | 15 (12 freight EVRP/VRP + 3 adjacent) |
| **Locally integrated** | 2 collections · **109** parser-validated instances |
| **Workflows** | 4 (smoke · custom validation · acquisition · PR validation) |
| **Latest strict validation** | 109 / 109 passed · 13 tests passed |
| **v0.5.0 adds** | `evrp` CLI + Python API · dataset cards · corpus lockfile · semantic checks (109/109 pass) |
| **Not yet done** | solver benchmarking · feasibility proofs · 13 catalogue-only collections |

## 🧭 Reading paths

| If you are… | Start here |
|---|---|
| New to EVRP | [Ch01 Goals](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch01-Introduction-and-Objectives) → [Ch02](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch02-From-TSP-to-EVRP) → [Ch03](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch03-EVRP-Variants-and-Taxonomy) → [Ch04](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch04-Energy-and-Charging-Models) |
| Looking for datasets | [Ch06 Landscape](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch06-Benchmark-Landscape) → [Ch07 Formats](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch07-Data-Formats-and-Parsers) → [Ch15 Framework](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch15-Ingestion-Framework-and-Roadmap) |
| Choosing tools | [Ch05 Methods](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch05-Solution-Methods) → [Ch08 Tools](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch08-Frameworks-and-Tools) |
| Into facility location | [Ch09](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch09-Facility-Location-Foundations) → [Ch10 p-dispersion & r-gathering](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch10-Dispersion-and-Gathering) → [Ch11 Quick commerce](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch11-Quick-Commerce-and-Supply-Chain-Networks) |
| Evaluating the lab | [Ch12](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch12-Lab-Design-and-Strategy) → [Ch13 Results](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch13-Experimental-Results) → [Ch14 Limits](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch14-Limitations-and-Reality-Gap) |
| Looking for research ideas | [Ch17](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch17-Research-Directions) → [Ch18 AI](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch18-AI-and-the-Future) → [Ch19](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch19-Research-Methodology) |
| Interested in industry | [Ch16 Case studies](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch16-Industry-Adoption) |

## 📚 Contents

### Part I — Foundations
1. [Goals, Objectives and Vision](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch01-Introduction-and-Objectives)
2. [From TSP to EVRP](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch02-From-TSP-to-EVRP)
3. [Variants and Taxonomy](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch03-EVRP-Variants-and-Taxonomy)
4. [Energy and Charging Models](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch04-Energy-and-Charging-Models)
5. [Solution Methods](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch05-Solution-Methods)

### Part II — Data and Tools
6. [Benchmark Landscape](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch06-Benchmark-Landscape)
7. [Data Formats, Parsers and Validation](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch07-Data-Formats-and-Parsers)
8. [Frameworks and Tools](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch08-Frameworks-and-Tools)

### Part III — Location and Supply Chain
9. [Facility Location Foundations](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch09-Facility-Location-Foundations)
10. [p-Dispersion and r-Gathering](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch10-Dispersion-and-Gathering)
11. [Quick Commerce and Network Design](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch11-Quick-Commerce-and-Supply-Chain-Networks)

### Part IV — The Simulation Lab
12. [Lab Design and Strategy](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch12-Lab-Design-and-Strategy)
13. [Experimental Results](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch13-Experimental-Results)
14. [Limitations and the Reality Gap](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch14-Limitations-and-Reality-Gap)
15. [Ingestion Framework and Roadmap](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch15-Ingestion-Framework-and-Roadmap)

### Part V — Industry and Future
16. [Industry Adoption and Case Studies](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch16-Industry-Adoption)
17. [Research Directions](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch17-Research-Directions)
18. [AI and the Future](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch18-AI-and-the-Future)
19. [Research Methodology](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch19-Research-Methodology)

### Appendices
- [Glossary](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Glossary) · [References](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/References)

## 🗺️ The big picture

```mermaid
flowchart LR
    A["EVRP problem<br/>paths + energy + charging"] --> B["Benchmarks<br/>15 catalogued sources"]
    B --> C["Ingestion lab<br/>GitHub Actions"]
    C --> D["Validated corpus<br/>109 instances"]
    D --> E["Solvers and AI<br/>future layers"]
    F["Facility location<br/>p-dispersion, r-gathering"] --> A
    E --> G["Industry practice<br/>Amazon, UPS, q-commerce"]
```

## 🤝 Using this wiki

- Numbered links like [[2]](https://epubs.siam.org/doi/book/10.1137/1.9781611973594 "Vehicle Routing: Problems, Methods, and Applications, 2nd ed., SIAM") open the cited work; every entry is in [References](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/References).
- Each chapter ends with **Questions and answers** and **Further reading**.
- Mathematics uses GitHub LaTeX; diagrams use Mermaid; figures are original unless credited.
- Corrections and extensions are welcome through the repository's issues and pull requests.
