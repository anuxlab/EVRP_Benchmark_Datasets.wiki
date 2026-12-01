# Ch04 · Energy and Charging Models

⬅️ [Ch03](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch03-EVRP-Variants-and-Taxonomy) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch05](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch05-Solution-Methods)

The realism of an EVRP model is decided by two sub-models: **how much energy an arc consumes** and **how fast a battery charges**. This chapter derives both, then covers station capacity and electricity prices.

## 1. Energy consumption

### Distance-proportional (baseline)

The simplest model — used in the Schneider/Goeke files — is $e_{ij}=h\,d_{ij}$, with constant consumption rate $h$ (the footer parameter `r`). It is easy to embed in a MILP, but ignores payload and terrain.

### Load-dependent energy

A vehicle with curb mass $m_0$ carrying load $u_{ij}$ on arc $(i,j)$ has mass $m_{ij}=m_0+u_{ij}$. Physical models take the tractive force as rolling resistance + grade + aerodynamic drag:

$$
F_{ij} = m_{ij}\,g\,(C_r\cos\theta_{ij}+\sin\theta_{ij}) + \tfrac12\rho\,C_d A\,v^2 ,
\qquad
e_{ij}=\frac{F_{ij}\,d_{ij}}{\eta}
$$

where $C_r$ is rolling resistance, $\theta_{ij}$ the road grade, $\rho$ air density, $C_dA$ drag area, $v$ speed and $\eta$ drivetrain efficiency. For small grades the energy is approximately **affine in load**:

$$
e_{ij}\approx \alpha_{ij}\,d_{ij} + \beta_{ij}\,d_{ij}\,u_{ij}, \qquad \beta_{ij}=\tfrac{g(C_r\cos\theta+\sin\theta)}{\eta}.
$$

That affine form is what lets load-dependent consumption stay linear: the product $u_{ij}x_{ij}$ is handled with flow variables. Load-dependent energy is a recorded family in the repository (EVRP-001) [[13]](https://doi.org/10.1109/CEC48606.2020.9185753 "A Benchmark Test Suite for the Electric Capacitated Vehicle Routing Problem, IEEE CEC 2020"), and mixed-fleet models with detailed consumption appear in [[7]](https://doi.org/10.1016/j.ejor.2015.01.049 "Routing a mixed fleet of electric and conventional vehicles, EJOR 245(1):81–99").

### Gradient and regenerative braking

On downhill arcs $\sin\theta\lt 0$, so $F_{ij}$ can become negative. With regeneration efficiency $\eta_r\in[0,1]$ the energy is $e_{ij}=F_{ij}d_{ij}/\eta$ for $F_{ij}\ge0$ and $\eta_r F_{ij}d_{ij}$ for $F_{ij}\lt 0$ — a **non-convex** piecewise function, so batteries may *gain* charge on an arc. Altitude data are provided in the gradient-aware EVRPTW dataset [[38]](https://data.mendeley.com/datasets/srfdbp2twv/1 "Mendeley Data, doi:10.17632/srfdbp2twv.1") (EVRP-009).

![Charging function](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-charging-curve.png)
*Figure 4.1 — Left: constant-rate vs nonlinear charging. Right: time to charge 20 → 100 % computed from the two curves (72 vs 108 min). Original illustration; the curve is stylised, not measured.*

## 2. Charging models

**Linear (constant rate).** $y^+=\min\{Q,\,y^-+\Delta t/g\}$; time to add $\Delta y$ is $g\,\Delta y$ — the model in [[6]](https://doi.org/10.1287/trsc.2013.0490 "The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations, Transportation Science 48(4):500–520").

**Partial recharge.** The amount charged $z_f\in[0,Q-y_f^-]$ becomes a decision. Keskin & Çatay show partial recharging lowers cost compared with always charging fully [[8]](https://doi.org/10.1016/j.trc.2016.01.013 "Partial recharge strategies for the EVRPTW, Transportation Research Part C 65:111–127"); Desaulniers et al. likewise find multiple and partial recharges reduce routing cost and fleet size [[9]](https://doi.org/10.1287/opre.2016.1535 "Exact algorithms for electric vehicle-routing problems with time windows, Operations Research 64(6):1388–1405").

**Nonlinear charging.** Real batteries charge fast until roughly 80 % and then taper (constant-current then constant-voltage). Montoya et al. model the charging function as concave, approximate it piecewise-linearly, and show that linear models can produce infeasible or costlier plans [[10]](https://doi.org/10.1016/j.trb.2017.02.004 "The electric vehicle routing problem with nonlinear charging function, Transportation Research Part B 103:87–110"). Let $g:\mathbb R_{\ge0}\to[0,Q]$ be the state of charge after charging for time $t$ from empty, concave and increasing with breakpoints $(\tau_k,\sigma_k)_{k=0}^K$. Time to go from $y^-$ to $y^+$ is

$$
\Delta t(y^-,y^+)=g^{-1}(y^+)-g^{-1}(y^-),\qquad
g^{-1}(y)=\tau_{k}+\frac{y-\sigma_k}{\sigma_{k+1}-\sigma_k}(\tau_{k+1}-\tau_k)\ \ \text{for}\ y\in[\sigma_k,\sigma_{k+1}].
$$

Because $g$ is concave, $g^{-1}$ is convex, and charging time is a *convex* function of the target level — so charging "just enough" at slow-taper stations is usually better than filling to 100 %. From Figure 4.1: $g^{-1}(20\%)=12$ min and $g^{-1}(100\%)=120$ min, giving 108 min versus 72 min under a straight-line model.

**Multiple technologies.** Chargers of different power (slow/normal/fast) are modelled with one $g_s$ per technology [[12]](https://doi.org/10.1016/j.tre.2014.09.003 "A heuristic approach for the green VRP with multiple technologies and partial recharges, Transportation Research Part E 71:111–128"). **Heterogeneous station attributes** are provided in a recent dataset [[21]](https://www.mdpi.com/2306-5729/11/4/83 "Electric Vehicle Routing with Time Windows and Heterogeneous Charging-Station Attribute Dataset, Data 11(4):83") and station-specific energy differences in [[39]](https://data.mendeley.com/datasets/4ktbt29z5x/1 "Mendeley Data, doi:10.17632/4ktbt29z5x.1").

## 3. Capacitated stations: queueing enters routing

If a station has $\kappa_f$ plugs, vehicles may have to wait. Froger et al. study this *capacitated charging station* case [[11]](https://doi.org/10.1287/trsc.2021.1111 "The Electric Vehicle Routing Problem with Capacitated Charging Stations, Transportation Science 56(2):460–482"). A scheduling view: let vehicle $v$ occupy a plug on $[a_v,b_v)$; then for every station $f$ and time $t$

$$
\sum_{v}\mathbf 1[\,a_v\le t\lt b_v,\ \text{station}(v)=f\,]\;\le\;\kappa_f .
$$

This is a *cumulative* constraint: unlike battery feasibility, it couples **different vehicles**, so routes can no longer be evaluated independently. DIMACS derives 240 capacitated instances from 120 nonlinear-charging instances by setting capacity to one or two chargers [[23]](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem "Implementation Challenge: Electric Vehicle Routing Problem (nonlinear charging, capacitated stations)").

## 4. Electricity prices and vehicle-to-grid

With time-of-use price $p(t)$ and charging power $P(t)\ge0$ (discharging $P(t)\lt 0$ under V2G) the energy cost over a stop is $\int_{a}^{b}p(t)P(t)\,dt$, discretised as $\sum_k p_k P_k\Delta$. Lin et al. study routing with charging **and discharging** under time-variant prices [[61]](https://doi.org/10.1016/j.trc.2021.103285 "Electric vehicle routing with charging/discharging under time-variant electricity prices, Transportation Research Part C 130:103285"), and a 2026 dataset extends EVRPTW instances with V2G and dynamic pricing [[37]](https://data.mendeley.com/datasets/dmnhggw478/1 "Mendeley Data, doi:10.17632/dmnhggw478.1") (EVRP-008). Degradation costs and grid constraints are further layers (see [Ch17](Ch17-Research-Directions)).

## In the lab

The lab's two integrated families cover **distance-proportional** energy with **linear** charging (EVRP-002, `Q,C,r,g,v`) and **load-dependent** E-CVRP files (EVRP-001: `ENERGY_CAPACITY`, `ENERGY_CONSUMPTION`). Nonlinear charging, gradients, V2G and station queues are **catalogued but not ingested** — they cannot be simulated or validated yet.

## Questions and answers

<details><summary><b>Q1. Why is the nonlinear charging function concave?</b></summary>

Charging power is roughly constant at low state of charge and tapers near full. A decreasing slope of $g$ means concavity. Hence the inverse time function is convex ($\Delta t$ grows faster at high SoC) [[10]](https://doi.org/10.1016/j.trb.2017.02.004 "The electric vehicle routing problem with nonlinear charging function, Transportation Research Part B 103:87–110").
</details>

<details><summary><b>Q2. Is regenerative braking convex or concave to model?</b></summary>

Neither: the sign change at $F=0$ with different coefficients makes the arc energy piecewise-linear and non-convex, which complicates exact models and is one reason gradients are a separate family.
</details>

<details><summary><b>Q3. Why does a capacitated station make the problem harder?</b></summary>

Because feasibility depends on *other* vehicles' timing at the station; evaluation of one route needs the schedule of the whole fleet.
</details>

<details><summary><b>Q4. What is the cheapest way to approximate nonlinear charging inside a MILP?</b></summary>

Use a piecewise-linear $g$ with few segments (two or three capture the taper) and enforce convex-combination or SOS2 variables; that preserves linearity at the cost of extra binaries.
</details>

## Further reading

[[10]](https://doi.org/10.1016/j.trb.2017.02.004 "The electric vehicle routing problem with nonlinear charging function, Transportation Research Part B 103:87–110") · [[11]](https://doi.org/10.1287/trsc.2021.1111 "The Electric Vehicle Routing Problem with Capacitated Charging Stations, Transportation Science 56(2):460–482") · [[8]](https://doi.org/10.1016/j.trc.2016.01.013 "Partial recharge strategies for the EVRPTW, Transportation Research Part C 65:111–127") · [[61]](https://doi.org/10.1016/j.trc.2021.103285 "Electric vehicle routing with charging/discharging under time-variant electricity prices, Transportation Research Part C 130:103285") · [[19]](https://doi.org/10.1016/j.rser.2021.111567 "Electric vehicle routing problem: a systematic review and a new comprehensive model with nonlinear energy recharging and consumption, Renewable & Sustainable Energy Reviews")

⬅️ [Ch03](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch03-EVRP-Variants-and-Taxonomy) · ➡️ [Ch05](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch05-Solution-Methods)
