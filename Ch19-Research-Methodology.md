# Ch19 · Research Methodology and Reproducibility

⬅️ [Ch18](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch18-AI-and-the-Future) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Glossary](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Glossary)

How to run an EVRP experiment so that others can trust and reproduce it.

## 1. Experiment card

Fill one card per experiment before running:

| Field | Example |
|---|---|
| Question / hypothesis | "Partial recharging reduces cost on EVRP-002 c-instances" |
| Dataset IDs + `evrp.lock` | `EVRP-002@sha256:…` |
| Formulation | EVRPTW, linear charging, objective: distance |
| Solver + version | e.g. PyVRP x.y [[51]](https://doi.org/10.1287/ijoc.2023.0055 "PyVRP: a high-performance VRP solver package, INFORMS Journal on Computing 36(4):943–955") |
| Parameters + seeds | 10 seeds |
| Stopping rule | 60 s wall-clock |
| Hardware / runner image | stated, not assumed |
| Output | route files + feasibility-checker report |

## 2. Statistics for stochastic solvers

For $n$ independent runs with objective values $z_1,\dots,z_n$ report mean $\bar z$, standard deviation $s$ and best value; give a confidence interval for the mean

$$
\bar z\ \pm\ t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt n}.
$$

Gap to the best known value $z^{\text{BKS}}$ is $\mathrm{gap}=100\,(\bar z-z^{\text{BKS}})/z^{\text{BKS}}$. For comparing two solvers on paired instances, use a paired non-parametric test (e.g. Wilcoxon signed-rank) rather than averages alone. Distinguish **proven optima** from **upper bounds** when quoting best-known values ([Ch15](Ch15-Ingestion-Framework-and-Roadmap)).

## 3. Feasibility checking

A solution is accepted only if an independent checker verifies, for each route: depot start/end; every customer served exactly once; load $\sum q_i\le C$; time windows; and battery $0\le y\le Q$ throughout with the stated charging model. Tolerances are stated (e.g. $10^{-6}$).

## 4. Fair comparison checklist

- [ ] Same instances (checksums match).
- [ ] Same objective and units; rounding stated.
- [ ] Same time limit and comparable hardware; runner type recorded [[102]](https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners: supported runners and hardware resources").
- [ ] Tuned parameters reported; tuning budget equal.
- [ ] Seeds and software versions recorded.
- [ ] Feasibility independently checked.

## 5. Reporting and citation

Cite the dataset record **and** its paper (e.g. [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520") [[35]](https://data.mendeley.com/datasets/h3mrm5dhxw/1 "Mendeley Data, doi:10.17632/h3mrm5dhxw.1")), state the snapshot, and attach the `evrp.lock`. Archive final manifests and reports in a durable location because CI artifacts expire [[103]](https://docs.github.com/en/actions/reference/usage-limits-billing-and-administration "Actions usage limits, billing and administration (job time limit, artifact retention)").

## Questions and answers

<details><summary><b>Q1. Why seeds if the algorithm is deterministic?</b></summary>

Most metaheuristics are stochastic; and even deterministic ones can vary with threading or library versions. Record seeds and versions regardless.
</details>

<details><summary><b>Q2. How many runs are enough?</b></summary>

Common practice is 10–30 runs per instance; more when variance is high. Report the number used.
</details>

<details><summary><b>Q3. Can I compare my results to published tables directly?</b></summary>

Only if objective, rounding, instance version and tolerances match; otherwise re-run baselines yourself.
</details>

## Further reading

[[2]](https://epubs.siam.org/doi/book/10.1137/1.9781611973594 "Vehicle Routing: Problems, Methods, and Applications, 2nd ed., SIAM") · [[4]](https://doi.org/10.1016/j.ejor.2016.08.012 "New benchmark instances for the Capacitated Vehicle Routing Problem, EJOR 257(3):845–858") · [[24]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing "Implementation Challenge: Vehicle Routing")

⬅️ [Ch18](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch18-AI-and-the-Future) · ➡️ [Glossary](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Glossary)
