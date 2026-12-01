# Ch16 · Industry Adoption and Case Studies

⬅️ [Ch15](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch15-Ingestion-Framework-and-Roadmap) · 🏠 [Home](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Home) · ➡️ [Ch17](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch17-Research-Directions)

This chapter connects the research in [Ch02–Ch05](Ch02-From-TSP-to-EVRP) and the location models in [Ch09–Ch11](Ch09-Facility-Location-Foundations) to real organisations. Each case lists **what is publicly documented**, the **use case** and the **reported benefit**, with the source.

> 🔎 **A note on evidence.** Companies seldom disclose their solver stack. Where a source does not name a framework, this chapter says so rather than guessing. Reported figures come from the cited company/vendor material or press unless stated otherwise.

```mermaid
flowchart LR
    R["Research:<br/>VRP, EVRP, location"] --> F["Frameworks:<br/>OR-Tools, PyVRP, Timefold, ..."]
    R --> C["Custom OR systems<br/>(e.g. UPS ORION)"]
    F --> P["Products and platforms"]
    C --> O["Operations"]
    P --> O
    D["Open data:<br/>Amazon routing dataset"] --> R
```

## Case studies

### 1. Amazon — electric last mile and open routing research

- **Fleet.** Amazon ordered 100,000 custom electric delivery vans from Rivian in 2019; as of Rivian's Q2 2026 report, reporting indicates more than 40,000 are in service [[95]](https://www.supplychain247.com/article/amazon-rivian-electric-delivery-van-fleet-40000/transportation "Amazon's Rivian electric delivery van fleet tops 40,000") [[96]](https://insideevs.com/news/803324/rivian-van-amazon-fleet-update-q2-2026/ "Amazon added 10,000 Rivian electric vans in just six months").
- **Research bridge.** With MIT, Amazon ran the *Last Mile Routing Research Challenge* [[97]](https://routingchallenge.mit.edu/ "Last Mile Routing Research Challenge") and released a dataset of 9,184 historical delivery routes across five US metro areas [[46]](https://doi.org/10.1287/trsc.2022.1173 "2021 Amazon Last Mile Routing Research Challenge: Data Set, Transportation Science 58(1):8–11") [[47]](https://aws.amazon.com/marketplace/pp/prodview-qnfsx6ndyocck "2021 Amazon Last Mile Routing Research Challenge Dataset (9,184 routes; CC BY-NC 4.0)"). Papers using it include constrained local search for last-mile routing [[98]](https://arxiv.org/abs/2112.15192 "Constrained local search for last-mile routing (arXiv:2112.15192)") and models that learn from drivers' behaviour [[67]](https://arxiv.org/abs/2205.04001 "Learning from Drivers to Tackle the Amazon Last Mile Routing Research Challenge (arXiv:2205.04001)").
- **Why it matters for EVRP.** As the fleet electrifies, routing must respect range and charging; the open dataset shows how real tours deviate from theoretical optima (about 12.9 % longer in [[98]](https://arxiv.org/abs/2112.15192 "Constrained local search for last-mile routing (arXiv:2112.15192)")), signalling that practical constraints and driver knowledge matter as much as distance.
- **Not public:** Amazon's production routing/solver stack and charging-optimisation internals.

### 2. UPS — ORION

- **System.** UPS's On-Road Integrated Optimization and Navigation (ORION) optimises driver routes at scale and won the 2016 INFORMS Franz Edelman Award [[99]](https://doi.org/10.1287/inte.2016.0875 "UPS optimizes delivery routes, Interfaces/INFORMS J. Applied Analytics 47(1):8–23") [[100]](https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/UPS-On-Road-Integrated-Optimization-and-Navigation-ORION-Project "UPS ORION project — Franz Edelman Award 2016").
- **Use case.** Daily route planning for tens of thousands of drivers, with dynamic re-optimisation.
- **Reported benefit.** INFORMS and the Interfaces paper describe savings on the order of hundreds of millions of dollars per year plus large reductions in miles driven, fuel and CO₂ [[99]](https://doi.org/10.1287/inte.2016.0875 "UPS optimizes delivery routes, Interfaces/INFORMS J. Applied Analytics 47(1):8–23") [[100]](https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/UPS-On-Road-Integrated-Optimization-and-Navigation-ORION-Project "UPS ORION project — Franz Edelman Award 2016").
- **Relevance.** ORION is a *custom* OR system rather than an open framework — an example of the "build" path; electrification adds energy and charging to the same planning problem.

### 3. Delivery Hero — quick-commerce middle mile on AWS

- **Use case.** Planning trucks from distribution centres to dark stores in a q-commerce network ([Ch11](Ch11-Quick-Commerce-and-Supply-Chain-Networks)).
- **Method.** A meta-heuristic route-optimisation solution on AWS.
- **Reported benefit (back-test).** 24 % cost reduction, 22 % less mileage, vehicle utilisation from 81 % to 96 %, planning time from 1–2.5 hours down to 5–10 minutes per distribution centre [[94]](https://aws.amazon.com/blogs/supply-chain/delivery-hero-reduces-middle-mile-costs-with-aws-powered-route-optimization/ "Delivery Hero reduces middle mile costs with AWS-powered route optimization, AWS Supply Chain blog").

### 4. Timefold — an open solver turned platform

- **What.** Timefold provides an open-source constraint solver with vehicle-routing models [[57]](https://docs.timefold.ai/timefold-solver/0.8.x/use-cases-and-examples/vehicle-routing/vehicle-routing "Timefold Solver documentation — vehicle routing") and a cloud platform for field-service and delivery planning.
- **Reported benefit.** Google Cloud's customer story reports that Timefold's customers see about a 25 % average reduction in travel time for field operations — a vendor/partner claim [[101]](https://cloud.google.com/customers/timefold "Timefold optimizes scheduling at scale with Google Cloud (customer story)").
- **Relevance.** Shows how open constraint-solving frameworks reach production through platform products; EV range and charging are modelled as additional constraints.

### 5. India's quick-commerce operators

- **Public context.** Business-school and consultancy studies describe dark-store networks, delivery-time promises and in-city warehousing [[92]](https://www.iima.ac.in/sites/default/files/2023-06/Q-com%20-%20Ranjekar%20%26%20Roy_0.pdf "Rise of Quick Commerce in India: business models and infrastructure requirements, IIM Ahmedabad") [[93]](https://www.alvarezandmarsal.com/sites/default/files/2023-04/In-City%20Warehousing%20-%20Urban%20Logistics%20Report_2.pdf "In-city warehousing — urban logistics report"); the academic literature offers dark-store location heuristics and micro-fulfilment network models [[90]](https://arxiv.org/abs/2312.11494 "Heuristic for optimisation of dark store facility locations for quick commerce businesses (arXiv:2312.11494)") [[91]](https://doi.org/10.1007/s10100-023-00893-x "Winning the race to customers with micro-fulfillment centers: an approach for network planning in quick commerce, Central European J. of Operations Research").
- **Not public:** individual companies' internal site-selection and routing methods.

## Summary table

| Organisation | Use case | Optimisation family | Framework status | Reported benefit | Source |
|---|---|---|---|---|---|
| Amazon | electric last-mile delivery; open routing data | VRP / EVRP-adjacent | stack not public | research platform; 40,000+ EV vans | [[95]](https://www.supplychain247.com/article/amazon-rivian-electric-delivery-van-fleet-40000/transportation "Amazon's Rivian electric delivery van fleet tops 40,000") [[46]](https://doi.org/10.1287/trsc.2022.1173 "2021 Amazon Last Mile Routing Research Challenge: Data Set, Transportation Science 58(1):8–11") |
| UPS | driver route planning | large-scale VRP | custom (ORION) | large annual savings reported | [[99]](https://doi.org/10.1287/inte.2016.0875 "UPS optimizes delivery routes, Interfaces/INFORMS J. Applied Analytics 47(1):8–23") [[100]](https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/UPS-On-Road-Integrated-Optimization-and-Navigation-ORION-Project "UPS ORION project — Franz Edelman Award 2016") |
| Delivery Hero | q-commerce middle mile | VRP / 2-echelon | meta-heuristic on AWS | −24 % cost (back-test) | [[94]](https://aws.amazon.com/blogs/supply-chain/delivery-hero-reduces-middle-mile-costs-with-aws-powered-route-optimization/ "Delivery Hero reduces middle mile costs with AWS-powered route optimization, AWS Supply Chain blog") |
| Timefold customers | field-service routing | VRPTW | open solver + platform | ~25 % less travel (vendor claim) | [[101]](https://cloud.google.com/customers/timefold "Timefold optimizes scheduling at scale with Google Cloud (customer story)") |
| q-commerce (India) | dark-store networks | location + routing | not disclosed | n/a | [[92]](https://www.iima.ac.in/sites/default/files/2023-06/Q-com%20-%20Ranjekar%20%26%20Roy_0.pdf "Rise of Quick Commerce in India: business models and infrastructure requirements, IIM Ahmedabad") [[93]](https://www.alvarezandmarsal.com/sites/default/files/2023-04/In-City%20Warehousing%20-%20Urban%20Logistics%20Report_2.pdf "In-city warehousing — urban logistics report") |

## Benefits and recurring patterns

1. **Cost and mileage:** consistent double-digit reductions reported where baselines were manual or simple.
2. **Planning time:** from hours to minutes (e.g. [[94]](https://aws.amazon.com/blogs/supply-chain/delivery-hero-reduces-middle-mile-costs-with-aws-powered-route-optimization/ "Delivery Hero reduces middle mile costs with AWS-powered route optimization, AWS Supply Chain blog")) — often the largest operational gain.
3. **Utilisation and sustainability:** higher vehicle fill and fewer miles reduce emissions.
4. **Open data accelerates research:** public datasets (Amazon, Solomon, CVRPLIB) create shared yardsticks [[46]](https://doi.org/10.1287/trsc.2022.1173 "2021 Amazon Last Mile Routing Research Challenge: Data Set, Transportation Science 58(1):8–11") [[3]](https://doi.org/10.1287/opre.35.2.254 "Algorithms for the VRP and scheduling problems with time window constraints, Operations Research 35(2):254–265") [[4]](https://doi.org/10.1016/j.ejor.2016.08.012 "New benchmark instances for the Capacitated Vehicle Routing Problem, EJOR 257(3):845–858").
5. **Build vs buy vs open:** custom (UPS) vs cloud platform (Delivery Hero on AWS) vs open framework + platform (Timefold).

## How the lab connects

The lab's EVRP corpus supports the *research* leg of this picture: shared, citable instances on which solvers and learning models can be compared. It does not yet provide the *operational* legs (live data, re-planning, charger APIs).

## Questions and answers

<details><summary><b>Q1. Which companies use OR-Tools, PyVRP or HGS in their core?</b></summary>

Public attribution is scarce. Documentation and papers describe the tools [[53]](https://developers.google.com/optimization/routing "Routing library documentation") [[51]](https://doi.org/10.1287/ijoc.2023.0055 "PyVRP: a high-performance VRP solver package, INFORMS Journal on Computing 36(4):943–955"), but companies rarely state which solver powers a production system. This wiki therefore only lists cases where a source says what was used or what was achieved.
</details>

<details><summary><b>Q2. Are the reported savings transferable to my fleet?</b></summary>

Not directly; they depend on baseline quality, network structure and constraints. Treat them as indications and run a back-test with your own data.
</details>

<details><summary><b>Q3. Why include UPS if it is not electric?</b></summary>

It is the best-documented large-scale routing deployment; its lessons (data quality, adoption, dynamic re-optimisation) apply to electric fleets, and EV constraints extend the same planning problem [[99]](https://doi.org/10.1287/inte.2016.0875 "UPS optimizes delivery routes, Interfaces/INFORMS J. Applied Analytics 47(1):8–23").
</details>

<details><summary><b>Q4. Where do EV-specific benefits show up?</b></summary>

In feasibility (not stranding vehicles), charging cost/time, and fleet sizing. Public quantified EV-routing case studies are still limited — a research gap ([Ch17](Ch17-Research-Directions)).
</details>

## Further reading

[[99]](https://doi.org/10.1287/inte.2016.0875 "UPS optimizes delivery routes, Interfaces/INFORMS J. Applied Analytics 47(1):8–23") · [[46]](https://doi.org/10.1287/trsc.2022.1173 "2021 Amazon Last Mile Routing Research Challenge: Data Set, Transportation Science 58(1):8–11") · [[94]](https://aws.amazon.com/blogs/supply-chain/delivery-hero-reduces-middle-mile-costs-with-aws-powered-route-optimization/ "Delivery Hero reduces middle mile costs with AWS-powered route optimization, AWS Supply Chain blog") · [[101]](https://cloud.google.com/customers/timefold "Timefold optimizes scheduling at scale with Google Cloud (customer story)") · [[97]](https://routingchallenge.mit.edu/ "Last Mile Routing Research Challenge")

⬅️ [Ch15](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch15-Ingestion-Framework-and-Roadmap) · ➡️ [Ch17](https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/Ch17-Research-Directions)
