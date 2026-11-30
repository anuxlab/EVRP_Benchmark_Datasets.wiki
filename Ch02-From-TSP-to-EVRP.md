# Ch02 · From TSP to EVRP — Problem Foundations

⬅️ [Ch01](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch01-Introduction-and-Objectives) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch03](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch03-EVRP-Variants-and-Taxonomy)

## Why electric routing is a different problem

The **travelling salesperson problem (TSP)** asks for the cheapest tour through a set of locations. The **vehicle routing problem (VRP)** generalises it to a fleet that leaves a depot to serve customers, introduced by Dantzig and Ramser for gasoline delivery trucks [[1]](https://doi.org/10.1287/mnsc.6.1.80 "The Truck Dispatching Problem, Management Science 6(1):80–91"). Adding capacity gives the **CVRP**; adding delivery windows gives the **VRPTW**, with Solomon's instances the classic benchmark [[3]](https://doi.org/10.1287/opre.35.2.254 "Algorithms for the VRP and scheduling problems with time window constraints, Operations Research 35(2):254–265"). The standard reference for all of this is Toth & Vigo [[2]](https://epubs.siam.org/doi/book/10.1137/1.9781611973594 "Vehicle Routing: Problems, Methods, and Applications, 2nd ed., SIAM").

An electric vehicle adds two coupled decisions that diesel routing mostly ignores: **energy feasibility** (the battery must never fall below a reserve) and **recharging** (when, where, how much, and for how long). Erdoğan and Miller-Hooks formulated the first *Green VRP* with limited driving range and sparse refuelling infrastructure [[5]](https://doi.org/10.1016/j.tre.2011.08.001 "A Green Vehicle Routing Problem, Transportation Research Part E 48(1):100–114"); Schneider, Stenger and Goeke then integrated recharging with time windows and capacity into the **EVRPTW** [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520").

![An EVRP route and battery profile](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-evrp-schematic.png)
*Figure 2.1 — An EVRP route (left) with its state-of-charge profile (right). Recharge visits reset the battery but consume time, which interacts with customer time windows. Original schematic.*

## The evolution of the problem

```mermaid
timeline
    title Milestones in routing with limited-range vehicles
    1959 : Dantzig and Ramser - Truck Dispatching Problem
    1987 : Solomon time-window benchmarks
    2012 : Green VRP - range limits and refuelling
    2014 : EVRPTW with recharging stations
    2015 : Mixed electric and conventional fleet
    2016 : Exact branch-price-and-cut for EVRPTW
    2017 : Nonlinear charging functions
    2020 : E-CVRP benchmark suite for CEC 2020
    2022 : Capacitated charging stations
    2025 : Two-echelon EVRP datasets
```

Milestones: [[1]](https://doi.org/10.1287/mnsc.6.1.80 "The Truck Dispatching Problem, Management Science 6(1):80–91"), [[3]](https://doi.org/10.1287/opre.35.2.254 "Algorithms for the VRP and scheduling problems with time window constraints, Operations Research 35(2):254–265"), [[5]](https://doi.org/10.1016/j.tre.2011.08.001 "A Green Vehicle Routing Problem, Transportation Research Part E 48(1):100–114"), [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520"), [[7]](https://doi.org/10.1016/j.ejor.2015.01.049 "Routing a mixed fleet of electric and conventional vehicles, EJOR 245(1):81–99"), [[9]](https://doi.org/10.1287/opre.2016.1535 "Exact algorithms for electric vehicle-routing problems with time windows, Operations Research 64(6):1388–1405"), [[10]](https://doi.org/10.1016/j.trb.2017.02.004 "The electric vehicle routing problem with nonlinear charging function, Transportation Research Part B 103:87–110"), [[13]](https://doi.org/10.1109/CEC48606.2020.9185753 "A Benchmark Test Suite for the Electric Capacitated Vehicle Routing Problem, IEEE CEC 2020"), [[11]](https://doi.org/10.1287/trsc.2021.1111 "The Electric Vehicle Routing Problem with Capacitated Charging Stations, Transportation Science 56(2):460–482"), [[15]](https://doi.org/10.1016/j.dib.2025.111470 "A dataset for two-echelon electric vehicle routing problems, Data in Brief 60:111470").

## Mathematics

### 1. The capacitated VRP

Let $G=(V,A)$ with $V=\{0\}\cup N$, depot $0$, customer set $N$, travel cost $c_{ij}$, demand $q_i$ and vehicle capacity $C$. With binary arc variables $x_{ij}$:

$$
\min \sum_{(i,j)\in A} c_{ij}\,x_{ij}
$$

subject to

$$
\sum_{j\in V} x_{ij}=1\quad\forall i\in N,\qquad
\sum_{i\in V} x_{ij}=1\quad\forall j\in N,\qquad
\sum_{j\in N} x_{0j}\le m,
$$

and the **rounded capacity cuts**

$$
\sum_{i\in S}\sum_{j\in S} x_{ij}\;\le\;|S|-\Big\lceil \tfrac{q(S)}{C}\Big\rceil\qquad \forall S\subseteq N,\ S\neq\emptyset,\quad q(S)=\sum_{i\in S}q_i .
$$

The cut says: a set of customers whose total demand needs at least $\lceil q(S)/C\rceil$ vehicles cannot be served by a single connected chain inside $S$. Since the number of subsets is exponential, solvers separate these cuts lazily [[2]](https://epubs.siam.org/doi/book/10.1137/1.9781611973594 "Vehicle Routing: Problems, Methods, and Applications, 2nd ed., SIAM").

### 2. The EVRPTW — adding energy, time and recharging

Following the structure of Schneider et al. [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520"), let $F'$ be the set of charging-station visits (with dummy copies so a station can be visited more than once), $Q$ the battery capacity, $h$ the energy consumed per unit distance, $g$ the *inverse* recharging rate (time per unit of energy), $y_i$ the state of charge on arrival at node $i$, $\tau_i$ the service start time, $[e_i,l_i]$ the time window and $s_i$ the service time. Selected constraints (big-$M$ form, sketched):

$$
e_i\le \tau_i\le l_i \qquad\text{(time windows)}
$$

$$
\tau_j \ge \tau_i + (t_{ij}+s_i)\,x_{ij} - l_0(1-x_{ij}) \qquad i\in V\cup\{0\}\ \text{(customers)}
$$

$$
\tau_j \ge \tau_i + t_{ij}x_{ij} + g\,(Q-y_i) - (l_0+gQ)(1-x_{ij}) \qquad i\in F'\ \text{(full recharge at a station)}
$$

$$
y_j \le y_i - h\,d_{ij}\,x_{ij} + Q\,(1-x_{ij})\qquad i\in V\ \text{(battery drops with distance)}
$$

$$
y_j \le Q - h\,d_{ij}\,x_{ij}\qquad i\in F'\cup\{0\}\ \text{(battery restored to } Q\text{ before leaving)}
$$

$$
0\le y_j\le Q ,\qquad 0\le u_j\le u_i-q_i x_{ij}+C(1-x_{ij})\ \text{(load)} .
$$

> 🧮 **Reading the dataset footer.** In the repository's Schneider/Goeke files the footer lists `Q` (battery), `C` (load capacity), `r` (consumption rate = the $h$ above), `g` (inverse refuelling rate) and `v` (speed). For example a file reports `Q = 77.75`, `C = 200`, `r = 1.0`, `g = 3.47`, `v = 1.0` — so charging an empty battery takes $g\,Q\approx 270$ time units, about 22% of the 1236-unit planning horizon of that instance.

### 3. Why it is hard

The EVRPTW contains the TSP as a special case (one customer set, no windows, no battery limit), so it is NP-hard. The battery constraint couples *consecutive* arcs through $y$, so feasibility is not a local property of one arc. Exact methods therefore use branch-price-and-cut with tailored resource-extension functions; Desaulniers et al. report solving all four of their EVRPTW variants for up to 100 customers and 21 recharging stations [[9]](https://doi.org/10.1287/opre.2016.1535 "Exact algorithms for electric vehicle-routing problems with time windows, Operations Research 64(6):1388–1405").

### 4. Feasibility of a fixed route (a useful sub-problem)

Given a *fixed* customer sequence, deciding where and how much to charge is the **fixed route vehicle charging problem** (FRVCP). Open-source solvers exist for it [[22]](https://github.com/nkullman/frvcpy "frvcpy: an open-source solver for the fixed route vehicle charging problem"), which is why many heuristics build a customer route first and insert charging afterwards.

## In the lab

The repository's `parse_solomon_evrptw` reads exactly these quantities (`Q`, `C`, `r`, `g`, `v`) from the 92 Schneider/Goeke files, and `validate_record` checks that a depot, customers and at least one station exist and that all five parameters are present ([Ch07](Ch07-Data-Formats-and-Parsers)). **Parsing is not solving**: nothing in the lab checks that the inequalities above admit a feasible solution.

## Questions and answers

<details><summary><b>Q1. Why can't I just use a CVRP solver and add "range = distance limit"?</b></summary>

A pure distance cap ignores that recharging *resets* the budget partway through a route and costs time. With a hard cap, routes needing a charge would be infeasible; with charging, they are feasible but their duration and time-window feasibility change. Energy also depends on load and terrain in richer models ([Ch04](Ch04-Energy-and-Charging-Models)).
</details>

<details><summary><b>Q2. What does the rounded capacity cut actually enforce?</b></summary>

For any customer set $S$, at least $\lceil q(S)/C\rceil$ vehicle routes must enter $S$. Equivalently, the arcs *inside* $S$ cannot form too many connected chains — otherwise the demand would be served by fewer vehicles than capacity allows.
</details>

<details><summary><b>Q3. Why dummy copies of charging stations?</b></summary>

Arc-based formulations index nodes uniquely. Allowing a station to be visited several times (by one or several vehicles) requires multiple copies of it in $F'$; their number is a modelling parameter that trades model size against flexibility [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520").
</details>

<details><summary><b>Q4. In the dataset footer, what is `g`?</b></summary>

The *inverse refuelling rate*: time needed to restore one unit of energy under the linear charging model of that dataset. Nonlinear charging replaces this single constant by a concave function ([Ch04](Ch04-Energy-and-Charging-Models)).
</details>

## Further reading

[[2]](https://epubs.siam.org/doi/book/10.1137/1.9781611973594 "Vehicle Routing: Problems, Methods, and Applications, 2nd ed., SIAM") · [[5]](https://doi.org/10.1016/j.tre.2011.08.001 "A Green Vehicle Routing Problem, Transportation Research Part E 48(1):100–114") · [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520") · [[9]](https://doi.org/10.1287/opre.2016.1535 "Exact algorithms for electric vehicle-routing problems with time windows, Operations Research 64(6):1388–1405") · [[17]](https://doi.org/10.1287/trsc.2015.0646 "Goods distribution with electric vehicles: review and research perspectives, Transportation Science 50(1):3–22") · [[18]](https://www.sciencedirect.com/science/article/pii/S0360835221005544 "The electric vehicle routing problem and its variations: a literature review, Computers & Industrial Engineering")

⬅️ [Ch01](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch01-Introduction-and-Objectives) · ➡️ [Ch03](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch03-EVRP-Variants-and-Taxonomy)
