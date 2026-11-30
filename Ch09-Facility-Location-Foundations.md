# Ch09 · Facility Location Foundations

⬅️ [Ch08](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch08-Frameworks-and-Tools) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch10](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch10-Dispersion-and-Gathering)

Routing decides *how* vehicles move; **location** decides *where* depots, dark stores and charging stations stand. The two are coupled: a poorly placed charger turns a feasible route into an infeasible one. Charging-infrastructure planning and quick-commerce network design are both facility-location problems, so the mathematics of this chapter and the next are the foundation for [Ch11](Ch11-Quick-Commerce-and-Supply-Chain-Networks).

![Three classical location objectives](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-location-models.png)
*Figure 9.1 — The same 46 demand points under three objectives: p-median (clusters), p-center (covering radius) and p-dispersion (facilities pushed apart). Original illustration; heuristic solutions, not optimal.*

## Notation

Demand points $I$ (weights $w_i$), candidate sites $J$, distances $d_{ij}$, open-site variables $y_j\in\{0,1\}$, assignment $x_{ij}\in\{0,1\}$ (customer $i$ served from $j$).

## 1. Uncapacitated facility location (UFLP)

$$
\min\ \sum_{j}f_j y_j+\sum_{i}\sum_{j} w_i d_{ij}x_{ij}
\quad\text{s.t.}\quad \sum_j x_{ij}=1\ \ \forall i,\qquad x_{ij}\le y_j\ \ \forall i,j .
$$

The *linking* constraint $x_{ij}\le y_j$ forbids assigning demand to a closed site. It is the "strong" formulation: aggregating it into $\sum_i x_{ij}\le |I|\,y_j$ has the same integer solutions but a much weaker LP relaxation.

## 2. p-median

Fix the number of facilities and minimise total (weighted) distance:

$$
\min \sum_{i,j} w_i d_{ij}x_{ij}\quad\text{s.t.}\quad \sum_j x_{ij}=1,\ \ x_{ij}\le y_j,\ \ \sum_j y_j=p .
$$

Hakimi proved that an optimal set of medians on a network can be restricted to **vertices** — the *node-optimality property* that makes the problem discrete [[62]](https://doi.org/10.1287/opre.12.3.450 "Optimum locations of switching centers and the absolute centers and medians of a graph, Operations Research 12(3):450–459"). ReVelle and Swain gave the integer-programming formulation above [[63]](https://doi.org/10.1111/j.1538-4632.1970.tb00142.x "Central facilities location, Geographical Analysis 2(1):30–42").

## 3. p-center (minimax)

Minimise the largest customer-to-facility distance. Introduce $R$:

$$
\min R\quad\text{s.t.}\quad \sum_j x_{ij}=1,\ \ x_{ij}\le y_j,\ \ \sum_j y_j=p,\ \ \sum_j d_{ij}x_{ij}\le R\ \ \forall i .
$$

p-center is NP-hard; Hochbaum and Shmoys give a **2-approximation** and show it is best possible unless P = NP [[67]](https://doi.org/10.1287/moor.10.2.180 "A best possible heuristic for the k-center problem, Mathematics of Operations Research 10(2):180–184"), and Gonzalez's *farthest-first traversal* gives the same factor for clustering to minimise the maximum intercluster distance [[68]](https://doi.org/10.1016/0304-3975(85)90224-5 "Clustering to minimize the maximum intercluster distance, Theoretical Computer Science 38:293–306"). Kariv and Hakimi analyse p-centers on networks [[66]](https://doi.org/10.1137/0137040 "An algorithmic approach to network location problems. I: the p-centers, SIAM J. Applied Math 37(3):513–538").

## 4. Covering models

**Set covering location** — open the fewest facilities such that every demand point lies within coverage distance $S$ of at least one: $\min\sum_j y_j$ s.t. $\sum_{j\in N_i}y_j\ge1$, with $N_i=\{j: d_{ij}\le S\}$ [[64]](https://doi.org/10.1287/opre.19.6.1363 "The location of emergency service facilities, Operations Research 19(6):1363–1373").

**Maximal covering location** — with only $p$ facilities, maximise covered demand: 

$$
\max\sum_i a_i z_i\quad\text{s.t.}\quad z_i\le\sum_{j\in N_i}y_j,\ \ \sum_j y_j=p,\ \ z_i,y_j\in\{0,1\}
$$

(Church & ReVelle [[65]](https://doi.org/10.1007/BF01942293 "The maximal covering location problem, Papers of the Regional Science Association 32:101–118")). Quick-commerce "delivery within 10–15 minutes" is a covering constraint with $S$ set by speed × time.

## 5. Flow-based refuelling: charging station location

Demand for charging is **flow-based**: drivers refuel *along* routes, not at home nodes. The **flow-refuelling location model** chooses $p$ station sites so as to capture the maximum flow of origin–destination paths that can complete their trips given vehicle range $\rho$; a path is *captured* when the stations placed along it (and at its endpoints, if any) let a vehicle of range $\rho$ complete the trip, i.e. no stretch the vehicle must drive between consecutive refuelling opportunities exceeds $\rho$ [[69]](https://doi.org/10.1016/j.seps.2004.03.001 "The flow-refueling location problem for alternative-fuel vehicles, Socio-Economic Planning Sciences 39(2):125–145"). This couples to EVRP: stations placed by FRLM define the set $F'$ that routing models then use.

## 6. Location–routing

Joint decisions on depots and routes are modelled by **location-routing problems (LRP)**, surveyed by Prodhon and Prins [[70]](https://ideas.repec.org/a/eee/ejores/v238y2014i1p1-17.html "A survey of recent research on location-routing problems, EJOR 238(1):1–17"). The capacitated LRP with micro-depots in quick commerce is treated in [Ch11](Ch11-Quick-Commerce-and-Supply-Chain-Networks) [[85]](https://doi.org/10.1007/s10100-023-00893-x "Winning the race to customers with micro-fulfillment centers: an approach for network planning in quick commerce, Central European J. of Operations Research").

```mermaid
flowchart LR
    L["Location<br/>where to open"] -->|"set of sites F"| R["Routing<br/>how to serve"]
    R -->|"route cost, energy use"| L
    L --> S["Station set F' for EVRP"]
    S --> R
```

## Complexity at a glance

| Problem | Status | Best known approximation |
|---|---|---|
| UFLP, p-median | NP-hard | constant factor (metric) |
| p-center | NP-hard | **2**, tight [[67]](https://doi.org/10.1287/moor.10.2.180 "A best possible heuristic for the k-center problem, Mathematics of Operations Research 10(2):180–184") |
| set covering / MCLP | NP-hard | greedy $(1-1/e)$ for max coverage |
| p-dispersion (max-min) | NP-hard | **2**, tight [[73]](https://doi.org/10.1287/opre.42.2.299 "Heuristic and special case algorithms for dispersion problems, Operations Research 42(2):299–310") ([Ch10](Ch10-Dispersion-and-Gathering)) |
| r-gathering (min-max) | NP-hard | **3**, tight for $r\ge 3$ [[78]](https://www.jstage.jst.go.jp/article/transfun/E99.A/6/E99.A_1149/_article/-char/en "On min-max r-gatherings (TCS 412(7):573–582) — 3-approximation and hardness as summarised in 'Faster Min-Max r-Gatherings', IEICE Trans. E99.A") |

## Questions and answers

<details><summary><b>Q1. Why does p-median care about vertices only?</b></summary>

On a network, the objective restricted to a single edge is concave in the position of the facility, so its minimum is at an endpoint — hence a vertex optimum exists [[62]](https://doi.org/10.1287/opre.12.3.450 "Optimum locations of switching centers and the absolute centers and medians of a graph, Operations Research 12(3):450–459").
</details>

<details><summary><b>Q2. p-median vs p-center — which fits emergency or fast-delivery services?</b></summary>

p-center, because it bounds the *worst* customer's distance. p-median minimises the average and may leave remote customers poorly served; delivery promises (e.g. 15 minutes) are worst-case constraints.
</details>

<details><summary><b>Q3. Why is flow-based demand important for chargers?</b></summary>

Because refuelling happens en route; a station is useful if it lies on many paths between origins and destinations, not only near population centres [[69]](https://doi.org/10.1016/j.seps.2004.03.001 "The flow-refueling location problem for alternative-fuel vehicles, Socio-Economic Planning Sciences 39(2):125–145").
</details>

<details><summary><b>Q4. Why do the "strong" linking constraints matter?</b></summary>

They tighten the LP bound, reducing branch-and-bound effort — important when solving location models with general MILP solvers.
</details>

## Further reading

[[62]](https://doi.org/10.1287/opre.12.3.450 "Optimum locations of switching centers and the absolute centers and medians of a graph, Operations Research 12(3):450–459") · [[65]](https://doi.org/10.1007/BF01942293 "The maximal covering location problem, Papers of the Regional Science Association 32:101–118") · [[69]](https://doi.org/10.1016/j.seps.2004.03.001 "The flow-refueling location problem for alternative-fuel vehicles, Socio-Economic Planning Sciences 39(2):125–145") · [[70]](https://ideas.repec.org/a/eee/ejores/v238y2014i1p1-17.html "A survey of recent research on location-routing problems, EJOR 238(1):1–17")

⬅️ [Ch08](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch08-Frameworks-and-Tools) · ➡️ [Ch10](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch10-Dispersion-and-Gathering)
