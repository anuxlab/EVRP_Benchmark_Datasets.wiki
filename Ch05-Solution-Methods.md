# Ch05 · Solution Methods for EVRP

⬅️ [Ch04](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch04-Energy-and-Charging-Models) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch06](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch06-Benchmark-Landscape)

No single method dominates. Exact algorithms certify optimality on small and medium instances; metaheuristics scale to hundreds or thousands of customers; learning-based methods trade a training cost for very fast inference. This chapter explains each family, the mathematics behind its core mechanism, and what the lab does (and does not) do with them.

```mermaid
flowchart TD
    M["EVRP solution methods"] --> E["Exact"]
    M --> H["Heuristic and metaheuristic"]
    M --> X["Matheuristic and hybrid"]
    M --> L["Learning-based"]
    E --> E1["Branch-price-and-cut<br/>labeling with REFs"]
    E --> E2["MILP with a general solver"]
    H --> H1["ALNS, VNS"]
    H --> H2["Hybrid genetic search"]
    H --> H3["Construct routes, then insert charging"]
    X --> X1["Set partitioning over route pool"]
    L --> L1["Attention / pointer policies, REINFORCE"]
    L --> L2["Multi-variant foundation models"]
```

## 1. Exact methods

**Branch-price-and-cut (BPC).** The master problem is a set partitioning over feasible routes; the pricing sub-problem is an *elementary shortest path problem with resource constraints* (ESPPRC) in which resources are time, load and battery. Desaulniers et al. develop BPC for four EVRPTW variants (single/multiple recharges × full/partial), using customised mono- and bidirectional labeling with resource extension functions (REFs), and solve instances with up to 100 customers and 21 stations [[9]](https://doi.org/10.1287/opre.2016.1535 "Exact algorithms for electric vehicle-routing problems with time windows, Operations Research 64(6):1388–1405").

A *label* at node $i$ is a tuple $(c,\tau,u,y)$ — cost, time, load and battery. Label $L_1$ **dominates** $L_2$ at the same node when

$$
c_1\le c_2,\quad \tau_1\le\tau_2,\quad u_1\le u_2,\quad y_1\ge y_2 ,
$$

(for the partial-recharge variants dominance must also account for the *function* of charge over time — the reason the REFs are "intricate and rather elaborate to derive" [[9]](https://doi.org/10.1287/opre.2016.1535 "Exact algorithms for electric vehicle-routing problems with time windows, Operations Research 64(6):1388–1405")). Dominated labels are discarded; efficiency is the whole game.

## 2. Metaheuristics

**Adaptive large neighbourhood search (ALNS).** Repeatedly *destroy* part of the solution (remove $k$ customers) and *repair* it (re-insert greedily or with regret), choosing operators adaptively. Ropke & Pisinger's scheme updates operator weights as

$$
w_i \leftarrow \lambda\,w_i + (1-\lambda)\,\frac{\pi_i}{\theta_i},
$$

where $\pi_i$ is the score earned by operator $i$ in the last segment, $\theta_i$ how often it was used and $\lambda$ a decay [[48]](https://doi.org/10.1287/trsc.1050.0135 "An adaptive large neighborhood search heuristic for the pickup and delivery problem with time windows, Transportation Science 40(4):455–472"). Worse solutions are accepted by simulated-annealing rule $\Pr[\text{accept}]=\exp\!\big(-(f(x')-f(x))/T\big)$. For EVRP, repair operators additionally insert **charging-station visits**.

**Hybrid genetic search (HGS).** A genetic algorithm with split-based crossover, local search and a *biased fitness* mixing cost rank and diversity rank,

$$
\mathrm{BF}(I)=\mathrm{rank}_{\text{cost}}(I)+\Big(1-\frac{n_{\text{elite}}}{n_{\text{pop}}}\Big)\,\mathrm{rank}_{\text{div}}(I),
$$

preserving diversity. HGS-CVRP is a state-of-the-art open-source CVRP solver [[49]](https://doi.org/10.1016/j.cor.2021.105643 "Hybrid genetic search for the CVRP: open-source implementation and SWAP* neighborhood, Computers & Operations Research 140:105643") [[50]](https://github.com/vidalt/HGS-CVRP "HGS-CVRP open-source implementation (GitHub)") and its ideas underlie PyVRP [[51]](https://doi.org/10.1287/ijoc.2023.0055 "PyVRP: a high-performance VRP solver package, INFORMS Journal on Computing 36(4):943–955"). HGS has no native battery model; EV extensions either evaluate energy inside the local search or post-process routes with a charging solver such as FRVCP tools [[22]](https://github.com/nkullman/frvcpy "frvcpy: an open-source solver for the fixed route vehicle charging problem").

**Variable neighbourhood search.** Akbay et al. apply VNS to the two-echelon EVRP with time windows [[14]](https://doi.org/10.3390/app12031014 "Variable neighborhood search for the two-echelon electric vehicle routing problem with time windows, Applied Sciences 12(3):1014").

## 3. Learning-based methods

*Neural combinatorial optimisation* learns a construction policy $\pi_\theta$ that outputs a route node by node. With the REINFORCE gradient and a baseline $b$ (Kool et al. use a greedy-rollout baseline):

$$
\nabla_\theta J(\theta)=\mathbb E_{s\sim\mathcal S,\ \pi\sim p_\theta(\cdot|s)}\big[(L(\pi)-b(s))\,\nabla_\theta\log p_\theta(\pi\mid s)\big].
$$

Kool et al. use an attention model for routing [[59]](https://arxiv.org/abs/1803.08475 "Attention, Learn to Solve Routing Problems! (ICLR 2019, arXiv:1803.08475)"). For EVs, Lin, Ghaddar and Nathwani build an attention + pointer-network + graph-embedding policy for EVRPTW and report solving instances too large for existing approaches [[60]](https://doi.org/10.1109/TITS.2021.3105232 "Deep reinforcement learning for the electric vehicle routing problem with time windows, IEEE T-ITS 23(8):11528–11538"); later work such as Edge-DIRECT targets heterogeneous EVRPTW [[62]](https://arxiv.org/abs/2407.01615 "Edge-DIRECT: DRL for heterogeneous EVRP with time-window constraints (arXiv:2407.01615)"). Libraries and "foundation model" efforts across VRP variants include RL4CO [[63]](https://doi.org/10.1145/3711896.3737433 "RL4CO: an extensive reinforcement learning for combinatorial optimization benchmark, KDD '25") and RouteFinder (48 VRP variants) [[64]](https://arxiv.org/abs/2406.15007 "RouteFinder: towards foundation models for vehicle routing problems, TMLR (arXiv:2406.15007)"). [Ch18](Ch18-AI-and-the-Future) discusses prospects and limits.

## 4. Comparing method families

| Property | BPC / exact | ALNS / HGS | Neural policy |
|---|---|---|---|
| Optimality proof | ✅ small/medium | ❌ | ❌ |
| Typical scale | ≤ ~100 customers in [[9]](https://doi.org/10.1287/opre.2016.1535 "Exact algorithms for electric vehicle-routing problems with time windows, Operations Research 64(6):1388–1405") | hundreds–thousands | thousands (inference) |
| Setup effort per variant | very high (REFs) | medium (operators) | training + data |
| Handles new constraints | hard | moderate | requires retraining/adapters |
| Needs training | no | no | yes |

## In the lab

**No solver is run in the lab.** The pull-request workflow explicitly does not execute optimisation solvers; the lab ensures that the *inputs* a solver would consume are acquired, hashed, parsed and described. The roadmap ([Ch15](Ch15-Ingestion-Framework-and-Roadmap)) adds solver adapters and standard solution checking.

## Questions and answers

<details><summary><b>Q1. Why do heuristics often insert charging after building the route?</b></summary>

Because for a *fixed* customer sequence, choosing where and how much to charge is a smaller problem (FRVCP) that can be solved exactly [[22]](https://github.com/nkullman/frvcpy "frvcpy: an open-source solver for the fixed route vehicle charging problem"); decoupling lets standard CVRP/VRPTW search machinery operate on the customer order.
</details>

<details><summary><b>Q2. What is a "resource extension function"?</b></summary>

A function that updates a label's resource values (time, load, battery) when extended along an arc. Feasibility and dominance rely on REFs being computed in constant time [[9]](https://doi.org/10.1287/opre.2016.1535 "Exact algorithms for electric vehicle-routing problems with time windows, Operations Research 64(6):1388–1405").
</details>

<details><summary><b>Q3. Why can't ALNS prove optimality?</b></summary>

It explores a neighbourhood stochastically and has no lower bound. It can match or beat exact methods on difficult instances in practice, but gives no certificate.
</details>

<details><summary><b>Q4. Can a neural policy guarantee battery feasibility?</b></summary>

Only if feasibility is enforced by *masking* infeasible actions during decoding; otherwise infeasible routes can be produced. Mask design is a core part of EVRP learning models [[60]](https://doi.org/10.1109/TITS.2021.3105232 "Deep reinforcement learning for the electric vehicle routing problem with time windows, IEEE T-ITS 23(8):11528–11538") [[62]](https://arxiv.org/abs/2407.01615 "Edge-DIRECT: DRL for heterogeneous EVRP with time-window constraints (arXiv:2407.01615)").
</details>

## Further reading

[[2]](https://epubs.siam.org/doi/book/10.1137/1.9781611973594 "Vehicle Routing: Problems, Methods, and Applications, 2nd ed., SIAM") · [[49]](https://doi.org/10.1016/j.cor.2021.105643 "Hybrid genetic search for the CVRP: open-source implementation and SWAP* neighborhood, Computers & Operations Research 140:105643") · [[48]](https://doi.org/10.1287/trsc.1050.0135 "An adaptive large neighborhood search heuristic for the pickup and delivery problem with time windows, Transportation Science 40(4):455–472") · [[9]](https://doi.org/10.1287/opre.2016.1535 "Exact algorithms for electric vehicle-routing problems with time windows, Operations Research 64(6):1388–1405") · [[60]](https://doi.org/10.1109/TITS.2021.3105232 "Deep reinforcement learning for the electric vehicle routing problem with time windows, IEEE T-ITS 23(8):11528–11538") · [[64]](https://arxiv.org/abs/2406.15007 "RouteFinder: towards foundation models for vehicle routing problems, TMLR (arXiv:2406.15007)")

⬅️ [Ch04](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch04-Energy-and-Charging-Models) · ➡️ [Ch06](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch06-Benchmark-Landscape)
