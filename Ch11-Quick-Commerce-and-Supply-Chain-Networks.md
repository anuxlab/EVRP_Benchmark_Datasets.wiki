# Ch11 · Quick Commerce and Supply-Chain Network Design

⬅️ [Ch10](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch10-Dispersion-and-Gathering) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch12](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch12-Lab-Design-and-Strategy)

**Quick commerce (q-commerce)** promises delivery of groceries and essentials in minutes. The promise converts directly into a *geometric constraint*: with a 10–15 minute window, a store can only serve customers within a small radius. That makes q-commerce one of the most visible real-world applications of facility location, dispersion and gathering — and, when fleets are electric, of EVRP.

## 1. How the business maps to optimisation

```mermaid
flowchart LR
    S["Suppliers"] --> CDC["Central / mother<br/>warehouse"]
    CDC -->|"middle mile<br/>VRP, 2nd echelon"| DS["Dark stores /<br/>micro-fulfilment centres"]
    DS -->|"last mile<br/>riders, bikes, EV"| C["Customers"]
    subgraph D1["Decisions"]
      L1["Where to open stores<br/>(location)"]
      L2["How many orders per store<br/>(gathering / capacity)"]
      L3["How far apart<br/>(dispersion)"]
      L4["Which route and charge<br/>(EVRP)"]
    end
```

| Business question | Optimisation model | Chapter |
|---|---|---|
| Where should dark stores go? | covering / p-median with delivery-time radius | [Ch09](Ch09-Facility-Location-Foundations) |
| Will two nearby stores steal each other's orders? | p-dispersion constraint | [Ch10](Ch10-Dispersion-and-Gathering) |
| Is each store busy enough to be viable? | r-gathering lower bound | [Ch10](Ch10-Dispersion-and-Gathering) |
| How do trucks replenish stores? | VRP / two-echelon routing | [Ch02](Ch02-From-TSP-to-EVRP), [Ch03](Ch03-EVRP-Variants-and-Taxonomy) |
| How do electric riders and vans stay charged? | EVRP / charging placement | [Ch04](Ch04-Energy-and-Charging-Models) |

## 2. The delivery-time constraint becomes a radius

Let the promise be $T_{\text{prom}}$, order picking/packing time $t_{\text{pick}}$, handover time $t_{\text{hand}}$ and average rider speed $\bar v$. The *maximum service radius* in road distance is

$$
R=\bar v\,\big(T_{\text{prom}}-t_{\text{pick}}-t_{\text{hand}}\big),
$$

and for an electric rider the energy-feasible radius is $R_{\text{EV}}=(Q-y_{\min})/(2h)$ from [Ch10](Ch10-Dispersion-and-Gathering). The binding value is $\min\{R,R_{\text{EV}}\}$. Example: $T_{\text{prom}}=15$ min, $t_{\text{pick}}+t_{\text{hand}}=6$ min and $\bar v=20$ km/h gives $R=20\times 9/60=3$ km.

## 3. What the literature and industry publish

**Dark-store location heuristics.** A 2023 paper proposes a heuristic for optimising dark-store facility locations for quick-commerce businesses [[90]](https://arxiv.org/abs/2312.11494 "Heuristic for optimisation of dark store facility locations for quick commerce businesses (arXiv:2312.11494)").

**Network planning with micro-fulfilment.** A study published in *Central European Journal of Operations Research* models network planning for quick commerce as a capacitated location-routing problem with micro depots and proposes a solution approach for it [[91]](https://doi.org/10.1007/s10100-023-00893-x "Winning the race to customers with micro-fulfillment centers: an approach for network planning in quick commerce, Central European J. of Operations Research").

**India's context.** IIM Ahmedabad's study discusses q-commerce business models and the infrastructure requirements for dark stores in India [[92]](https://www.iima.ac.in/sites/default/files/2023-06/Q-com%20-%20Ranjekar%20%26%20Roy_0.pdf "Rise of Quick Commerce in India: business models and infrastructure requirements, IIM Ahmedabad"), and a consultancy report examines in-city warehousing for urban logistics [[93]](https://www.alvarezandmarsal.com/sites/default/files/2023-04/In-City%20Warehousing%20-%20Urban%20Logistics%20Report_2.pdf "In-city warehousing — urban logistics report").

**Delivery Hero (middle mile).** In an AWS case study, Delivery Hero's quick-commerce business built a route-optimisation solution for the *middle mile* — trucks moving stock from distribution centres to dark stores — using a meta-heuristic solver. The back-test reported a **24 % cost reduction**, **22 % lower mileage**, vehicle utilisation increasing from **81 % to 96 %**, and planning time cut from 1–2.5 hours to 5–10 minutes per distribution centre [[94]](https://aws.amazon.com/blogs/supply-chain/delivery-hero-reduces-middle-mile-costs-with-aws-powered-route-optimization/ "Delivery Hero reduces middle mile costs with AWS-powered route optimization, AWS Supply Chain blog"). These are the company's and AWS's reported numbers from back-testing, not an independent audit.

> 🔎 **What is and is not public.** Companies such as Blinkit, Zepto, Swiggy Instamart or Getir publish little about the internals of their site-selection and routing systems. The mathematics here is therefore the **standard modelling vocabulary**; what a given company runs in production is generally *not* public. Treat statements about specific internal methods as unknown unless cited.

## 4. A model that combines the constraints

Using the MILP of [Ch10](Ch10-Dispersion-and-Gathering) Part C with orders $w_i$ per demand cell:

$$
\min \underbrace{\sum_j f_j y_j}_{\text{rent, capex}}+\underbrace{\sum_{i,j}w_i c_{ij}x_{ij}}_{\text{last-mile cost}}+\underbrace{\lambda\sum_{j}\big(\textstyle\sum_i w_i x_{ij}-\mu_j\big)^2}_{\text{load imbalance (optional)}}
$$

subject to coverage $x_{ij}\le a_{ij}y_j$ with $a_{ij}=\mathbf 1[d_{ij}\le\min(R,R_{\text{EV}})]$, throughput $r\,y_j\le\sum_i w_i x_{ij}\le K\,y_j$, and dispersion $y_j+y_k\le1$ for pairs closer than $\delta$. Extend with a **second echelon**: trucks carrying flow $z_{kj}$ from a mother warehouse $k$ to store $j$ with capacity and fleet limits, i.e. the two-echelon routing structure studied in the EV setting by [[14]](https://doi.org/10.3390/app12031014 "Variable neighborhood search for the two-echelon electric vehicle routing problem with time windows, Applied Sciences 12(3):1014") [[16]](https://arxiv.org/abs/2412.06671 "Mathematical formulations and results regarding two-echelon electric vehicle routing problems (arXiv:2412.06671)").

![Network design](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/fig-darkstore-design.png)
*Figure 11.1 — The three spatial constraints acting at once (original illustration).*

## 5. Estimating $w_i$ — the data side

Demand cells need forecasts. Typical inputs: historical order locations, time-of-day profiles, catchment demographics. The *quality of $w_i$* often dominates solver choice; a perfect optimum on bad demand is wasted. (This is where AI forecasting enters — see [Ch18](Ch18-AI-and-the-Future).)

## 6. Other supply-chain problems in the same family

| Problem | Core idea | Related model |
|---|---|---|
| Hub location | route flows via few hubs | location-routing [[76]](https://ideas.repec.org/a/eee/ejores/v238y2014i1p1-17.html "A survey of recent research on location-routing problems, EJOR 238(1):1–17") |
| Cross-docking, middle-mile | consolidate trucks | two-echelon VRP [[14]](https://doi.org/10.3390/app12031014 "Variable neighborhood search for the two-echelon electric vehicle routing problem with time windows, Applied Sciences 12(3):1014") |
| Charging-hub siting for fleets | station set for EVRP | flow-refuelling [[75]](https://doi.org/10.1016/j.seps.2004.03.001 "The flow-refueling location problem for alternative-fuel vehicles, Socio-Economic Planning Sciences 39(2):125–145") |
| Fleet sizing | vehicles vs service level | VRP with fleet decision [[2]](https://epubs.siam.org/doi/book/10.1137/1.9781611973594 "Vehicle Routing: Problems, Methods, and Applications, 2nd ed., SIAM") |

## Questions and answers

<details><summary><b>Q1. Why isn't a plain p-median enough for dark stores?</b></summary>

It minimises *average* distance and ignores the hard delivery-time promise, store viability and cannibalisation. Coverage (radius), gathering (minimum orders) and dispersion (minimum gap) capture those.
</details>

<details><summary><b>Q2. How do electric fleets change the location problem?</b></summary>

They shrink the usable radius to $R_{\text{EV}}$ and add charger placement; flow-based station models then feed the routing model's station set [[75]](https://doi.org/10.1016/j.seps.2004.03.001 "The flow-refueling location problem for alternative-fuel vehicles, Socio-Economic Planning Sciences 39(2):125–145").
</details>

<details><summary><b>Q3. Which public sources should I trust for company claims?</b></summary>

Prefer peer-reviewed work, company-authored case studies with explicit numbers and methods (e.g. [[94]](https://aws.amazon.com/blogs/supply-chain/delivery-hero-reduces-middle-mile-costs-with-aws-powered-route-optimization/ "Delivery Hero reduces middle mile costs with AWS-powered route optimization, AWS Supply Chain blog")), and reports with named authors [[92]](https://www.iima.ac.in/sites/default/files/2023-06/Q-com%20-%20Ranjekar%20%26%20Roy_0.pdf "Rise of Quick Commerce in India: business models and infrastructure requirements, IIM Ahmedabad"); treat press articles as secondary.
</details>

<details><summary><b>Q4. Is the Delivery Hero 24 % saving something I can expect?</b></summary>

No — it is a back-test in one market with a specific network (four distribution centres, 150+ stores). Savings depend on baseline planning quality and network structure [[94]](https://aws.amazon.com/blogs/supply-chain/delivery-hero-reduces-middle-mile-costs-with-aws-powered-route-optimization/ "Delivery Hero reduces middle mile costs with AWS-powered route optimization, AWS Supply Chain blog").
</details>

## Further reading

[[90]](https://arxiv.org/abs/2312.11494 "Heuristic for optimisation of dark store facility locations for quick commerce businesses (arXiv:2312.11494)") · [[91]](https://doi.org/10.1007/s10100-023-00893-x "Winning the race to customers with micro-fulfillment centers: an approach for network planning in quick commerce, Central European J. of Operations Research") · [[92]](https://www.iima.ac.in/sites/default/files/2023-06/Q-com%20-%20Ranjekar%20%26%20Roy_0.pdf "Rise of Quick Commerce in India: business models and infrastructure requirements, IIM Ahmedabad") · [[94]](https://aws.amazon.com/blogs/supply-chain/delivery-hero-reduces-middle-mile-costs-with-aws-powered-route-optimization/ "Delivery Hero reduces middle mile costs with AWS-powered route optimization, AWS Supply Chain blog") · [[76]](https://ideas.repec.org/a/eee/ejores/v238y2014i1p1-17.html "A survey of recent research on location-routing problems, EJOR 238(1):1–17")

⬅️ [Ch10](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch10-Dispersion-and-Gathering) · ➡️ [Ch12](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch12-Lab-Design-and-Strategy)
