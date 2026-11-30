# Ch10 · Dispersion and Gathering: p-dispersion and r-gathering

⬅️ [Ch09](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch09-Facility-Location-Foundations) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch11](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch11-Quick-Commerce-and-Supply-Chain-Networks)

Classical location models pull facilities *toward* demand. Two newer families push in the opposite direction:

- **p-dispersion** keeps facilities **apart** (avoid cannibalisation, risk concentration, obnoxious facilities).
- **r-gathering** keeps every open facility **busy enough** (a minimum number of customers per facility).

Both matter for EV logistics: you do not want two dark stores or two charging hubs stealing each other's demand, nor a hub that serves three customers a day.

## Part A — p-dispersion

### Definition

Given a finite set $V$ with metric $d$ and an integer $p$, choose $P\subseteq V$, $|P|=p$, to maximise the **minimum pairwise distance**:

$$
\mathrm{PDP}:\qquad \max_{P\subseteq V,\ |P|=p}\ \ \min_{i\ne j\in P} d_{ij}.
$$

Kuby introduced the integer-programming models for facility dispersion — both the *p-dispersion* (max-min) and *maxisum* (max-sum) versions [[71]](https://doi.org/10.1111/j.1538-4632.1987.tb00133.x "Programming models for facility dispersion: the p-dispersion and maxisum dispersion problems, Geographical Analysis 19(4):315–329"); Erkut studied the discrete problem, proving NP-hardness and proposing exact and heuristic methods [[72]](https://doi.org/10.1016/0377-2217(90)90297-O "The discrete p-dispersion problem, EJOR 46(1):48–60"). Reviews of the whole "diversity and dispersion" field are in [[75]](https://ideas.repec.org/a/eee/ejores/v299y2022i3p795-813.html "A review on discrete diversity and dispersion maximization from an OR perspective, EJOR 299(3):795–813") [[76]](https://doi.org/10.1007/978-3-031-38310-6_2 "The origins of discrete diversity, in: Discrete Diversity and Dispersion Maximization, Springer").

### Derivation 1 — a MILP model

Variables $y_i\in\{0,1\}$ ($i$ selected) and a continuous $D$ for the minimum gap. We need $D\le d_{ij}$ **only when both** $i$ and $j$ are selected. Use a big-$M$:

$$
\max D\quad\text{s.t.}\quad D\le d_{ij}+M_{ij}\,(2-y_i-y_j)\ \ \forall i<j,\qquad \sum_i y_i=p,\qquad y_i\in\{0,1\}.
$$

*Why it works.* If $y_i=y_j=1$, the right side equals $d_{ij}$, so $D\le d_{ij}$. If at least one is $0$, the right side is at least $d_{ij}+M_{ij}$. Choosing $M_{ij}=d_{\max}-d_{ij}$ (with $d_{\max}=\max_{kl}d_{kl}$) makes that at least $d_{\max}$, and since $D\le d_{\max}$ always, the constraint is vacuous. The tightest valid $M_{ij}$ matters: weak big-$M$ gives a weak LP relaxation. A compact reformulation exploiting the ordered distance values improves the bound [[74]](https://ideas.repec.org/a/eee/ejores/v256y2017i1p62-67.html "A new compact formulation for the discrete p-dispersion problem, EJOR 256(1):62–67").

### Derivation 2 — decision version and conflict graph

For a threshold $\delta$, define the conflict graph $E_\delta=\{\{i,j\}: d_{ij}\lt\delta\}$. Then "is there a set of $p$ sites with all pairwise gaps $\ge\delta$?" is exactly **independent set of size $p$** in $E_\delta$:

$$
y_i+y_j\le 1\ \ \forall\{i,j\}\in E_\delta,\qquad \sum_i y_i\ge p .
$$

Binary-searching $\delta$ over the sorted distinct values of $d_{ij}$ solves PDP using this feasibility test; clique cuts strengthen it.

### Derivation 3 — duality with p-center

**Claim** (Kuby): if $D^*_p$ is the optimal p-dispersion value and $R^*_{p-1}$ the optimal $(p-1)$-center radius over the same set, then

$$
\tfrac12\,D^*_p\ \le\ R^*_{p-1}.
$$

*Proof.* Take an optimal dispersion set $P$ with $|P|=p$ and pairwise distances $\ge D^*_p$. Take an optimal $(p-1)$-center solution with radius $R^*_{p-1}$. By the pigeonhole principle two points $a,b\in P$ are assigned to the same center $c$. By the triangle inequality $D^*_p\le d(a,b)\le d(a,c)+d(c,b)\le 2R^*_{p-1}$. $\square$

This is the "weak duality" noted in the literature [[71]](https://doi.org/10.1111/j.1538-4632.1987.tb00133.x "Programming models for facility dispersion: the p-dispersion and maxisum dispersion problems, Geographical Analysis 19(4):315–329"): dispersion and covering are two sides of the same geometry.

### Approximation

PDP is NP-hard to approximate within a factor better than 2 in general metric spaces, and the greedy **farthest-first traversal** — start from any point and repeatedly add the point farthest from the current set — achieves ratio 2 [[73]](https://doi.org/10.1287/opre.42.2.299 "Heuristic and special case algorithms for dispersion problems, Operations Research 42(2):299–310"). This is the same traversal Gonzalez used for p-center [[68]](https://doi.org/10.1016/0304-3975(85)90224-5 "Clustering to minimize the maximum intercluster distance, Theoretical Computer Science 38:293–306") — a direct algorithmic consequence of the duality above.

### Related models

*Maxisum dispersion* maximises the **sum** of pairwise distances (tends to put points at the extremes) [[71]](https://doi.org/10.1111/j.1538-4632.1987.tb00133.x "Programming models for facility dispersion: the p-dispersion and maxisum dispersion problems, Geographical Analysis 19(4):315–329") [[77]](https://arxiv.org/abs/1203.6397 "Max-sum diversification, monotone submodular functions and dynamic updates (arXiv:1203.6397)"); Ravi et al. study both variants with heuristics and special cases [[73]](https://doi.org/10.1287/opre.42.2.299 "Heuristic and special case algorithms for dispersion problems, Operations Research 42(2):299–310").

## Part B — r-gathering

### Definition

Given customers $C$, facilities $F$, an assignment cost $\mathrm{co}(c,f)$ and an opening cost $\mathrm{op}(f)$, an **$r$-gathering** opens a subset $F'\subseteq F$ and assigns every customer to one open facility so that **each open facility receives at least $r$ customers**. The *min-max* objective is

$$
\min\ \max\Big\{\ \max_{c}\ \mathrm{co}(c,A(c)),\ \ \max_{f\in F'}\ \mathrm{op}(f)\Big\}.
$$

Armon introduced min-max $r$-gatherings; Armon's results are summarised in later work: a **3-approximation** exists and it is **NP-hard to approximate within a factor smaller than 3 for $r\ge 3$** [[78]](https://www.jstage.jst.go.jp/article/transfun/E99.A/6/E99.A_1149/_article/-char/en "On min-max r-gatherings (TCS 412(7):573–582) — 3-approximation and hardness as summarised in 'Faster Min-Max r-Gatherings', IEICE Trans. E99.A"). Akagi and Nakano give polynomial algorithms for the problem **on a line** [[79]](https://doi.org/10.1007/978-3-319-19647-3_3 "On r-gatherings on the line, FAW 2015, LNCS 9130") [[80]](https://www.jstage.jst.go.jp/article/transinf/E100.D/3/E100.D_2016FCP0007/_article "On r-gatherings on the line, IEICE Trans. Inf. & Syst. E100.D(3):428–433"), and Kumabe and Maehara study parameterised algorithms and tree/spider metrics [[82]](https://arxiv.org/abs/1907.04088 "r-Gather clustering and r-gathering on spider: FPT algorithms and hardness (arXiv:1907.04088)") [[83]](https://arxiv.org/abs/1907.04087 "PTAS and exact algorithms for r-gathering problems on tree (arXiv:1907.04087)"). Nakano shows applications such as assigning proximity facilities for gatherings [[81]](https://www.jstage.jst.go.jp/article/transinf/E107.D/3/E107.D_2023EDP7181/_article/-char/en "Assigning proximity facilities for gatherings, IEICE Trans. Inf. & Syst. E107.D(3):383–385").

![r-gathering illustration](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-r-gathering.png)
*Figure 10.1 — Left: nearest-facility assignment leaves some facilities with only two customers. Right: with $r=5$ only facilities that can be filled remain open. Original illustration.*

### Derivation 4 — a MILP model

With $x_{cf},y_f\in\{0,1\}$ and bottleneck variable $T$:

$$
\begin{aligned}
\min\ & T\\
\text{s.t. } & \sum_{f}x_{cf}=1 &&\forall c &&\text{(each customer assigned)}\\
& x_{cf}\le y_f &&\forall c,f &&\text{(only to open facilities)}\\
& \sum_{c}x_{cf}\ge r\,y_f &&\forall f &&\text{(gathering: lower bound)}\\
& \mathrm{co}(c,f)\,x_{cf}\le T &&\forall c,f\\
& \mathrm{op}(f)\,y_f\le T &&\forall f .
\end{aligned}
$$

*Derivation of the gathering constraint.* If $y_f=0$ it reads $\sum_c x_{cf}\ge0$ (no restriction, and the linking constraint forces the sum to $0$). If $y_f=1$ it forces at least $r$ assigned customers. Necessary conditions follow immediately: $|C|\ge r$ whenever any facility opens, and at most $\lfloor |C|/r\rfloor$ facilities can be open.

### Derivation 5 — threshold + flow (why it is polynomial for a fixed open set)

Fix a threshold $T$. Keep only edges with $\mathrm{co}(c,f)\le T$ and facilities with $\mathrm{op}(f)\le T$. For a *given* open set $F'$, finding an assignment that meets every lower bound $r$ is a **flow with lower bounds** on a bipartite graph — solvable in polynomial time. Hard part: *choosing* $F'$. Approximation algorithms binary-search $T$ and then select facilities greedily and merge clusters that are too small; the guarantee of 3 arises from chaining triangle-inequality bounds across several customer–facility hops. Treat this as an intuition only; see [[78]](https://www.jstage.jst.go.jp/article/transfun/E99.A/6/E99.A_1149/_article/-char/en "On min-max r-gatherings (TCS 412(7):573–582) — 3-approximation and hardness as summarised in 'Faster Min-Max r-Gatherings', IEICE Trans. E99.A") for the actual algorithm and proof.

### Cost variants

When facilities have costs, the *lower-bounded facility location* problem (minimise opening + assignment cost subject to the same lower bound) is a close relative; the **r-gather clustering** variant (no facility choice) is also hard to approximate: the literature reports a factor-2 algorithm with matching hardness for general metrics [[78]](https://www.jstage.jst.go.jp/article/transfun/E99.A/6/E99.A_1149/_article/-char/en "On min-max r-gatherings (TCS 412(7):573–582) — 3-approximation and hardness as summarised in 'Faster Min-Max r-Gatherings', IEICE Trans. E99.A") [[82]](https://arxiv.org/abs/1907.04088 "r-Gather clustering and r-gathering on spider: FPT algorithms and hardness (arXiv:1907.04088)").

## Part C — Putting them together for EV logistics

Real networks need *both* constraints plus coverage and energy:

$$
\begin{aligned}
\min\ & \sum_j f_j y_j+\sum_{i,j}w_i\,c_{ij}\,x_{ij}\\
\text{s.t. } & \sum_j x_{ij}=1,\quad x_{ij}\le a_{ij}\,y_j &&\text{(a}_{ij}=1\text{ iff } d_{ij}\le R\text{: coverage)}\\
& r\,y_j\le \sum_i w_i x_{ij}\le K\,y_j &&\text{(gathering and capacity)}\\
& y_j+y_k\le 1\ \ \forall\, d_{jk}\lt\delta &&\text{(dispersion)}\\
& \sum_j f_j y_j\le B &&\text{(budget).}
\end{aligned}
$$

For electric fleets the radius is not free: for out-and-back deliveries from a store with usable battery $Q-y_{\min}$ and consumption $h$ per unit distance,

$$
R\;\le\;R_{\text{EV}}=\frac{Q-y_{\min}}{2\,h}\qquad(\text{ignoring load-dependence and detours}).
$$

![Dark-store design](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-darkstore-design.png)
*Figure 10.2 — A network design with coverage radius, dispersion gap and minimum throughput at the same time (original illustration).*

## In the lab

The lab does **not** implement these models yet; they define the *next* experiment class: take the Schneider/Goeke station coordinates as candidate sites and study how station dispersion and gathering interact with route feasibility ([Ch17](Ch17-Research-Directions)).

## Questions and answers

<details><summary><b>Q1. Why does p-dispersion use big-M and why is it weak?</b></summary>

Because "minimum over selected pairs" is not linear; the big-$M$ deactivates unselected pairs. Large $M$ gives a weak LP relaxation, so tight values $M_{ij}=d_{\max}-d_{ij}$ or the conflict-graph form are used [[74]](https://ideas.repec.org/a/eee/ejores/v256y2017i1p62-67.html "A new compact formulation for the discrete p-dispersion problem, EJOR 256(1):62–67").
</details>

<details><summary><b>Q2. How is p-dispersion different from p-center?</b></summary>

p-center places facilities *near* demand to minimise the worst service distance; p-dispersion maximises the *gap between facilities*. They are connected through the factor-2 relation $D^*_p\le 2R^*_{p-1}$ derived above [[71]](https://doi.org/10.1111/j.1538-4632.1987.tb00133.x "Programming models for facility dispersion: the p-dispersion and maxisum dispersion problems, Geographical Analysis 19(4):315–329").
</details>

<details><summary><b>Q3. What does the lower bound $r$ model in logistics?</b></summary>

A minimum throughput so that a store, hub or charging site is economically viable; below it the site is closed and its demand reassigned.
</details>

<details><summary><b>Q4. Is r-gathering the same as capacitated location?</b></summary>

No — it is the opposite constraint. Capacitated location bounds each facility from **above**; r-gathering bounds it from **below**. Real designs often need both (set $K$ and $r$ above).
</details>

<details><summary><b>Q5. Which method should I use in practice?</b></summary>

For moderate size, the MILPs above with a general solver; for large instances, farthest-first for dispersion and the threshold-based heuristics for gathering, then local search.
</details>

## Further reading

[[71]](https://doi.org/10.1111/j.1538-4632.1987.tb00133.x "Programming models for facility dispersion: the p-dispersion and maxisum dispersion problems, Geographical Analysis 19(4):315–329") · [[72]](https://doi.org/10.1016/0377-2217(90)90297-O "The discrete p-dispersion problem, EJOR 46(1):48–60") · [[73]](https://doi.org/10.1287/opre.42.2.299 "Heuristic and special case algorithms for dispersion problems, Operations Research 42(2):299–310") · [[75]](https://ideas.repec.org/a/eee/ejores/v299y2022i3p795-813.html "A review on discrete diversity and dispersion maximization from an OR perspective, EJOR 299(3):795–813") · [[78]](https://www.jstage.jst.go.jp/article/transfun/E99.A/6/E99.A_1149/_article/-char/en "On min-max r-gatherings (TCS 412(7):573–582) — 3-approximation and hardness as summarised in 'Faster Min-Max r-Gatherings', IEICE Trans. E99.A") · [[80]](https://www.jstage.jst.go.jp/article/transinf/E100.D/3/E100.D_2016FCP0007/_article "On r-gatherings on the line, IEICE Trans. Inf. & Syst. E100.D(3):428–433") · [[82]](https://arxiv.org/abs/1907.04088 "r-Gather clustering and r-gathering on spider: FPT algorithms and hardness (arXiv:1907.04088)")

⬅️ [Ch09](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch09-Facility-Location-Foundations) · ➡️ [Ch11](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch11-Quick-Commerce-and-Supply-Chain-Networks)
