---
title: "NVIDIA Sends Its Terrestrial Supercomputer to Orbit"
excerpt: "Kyber Galaxy, a space data center codesigned with SpaceX on the Vera Rubin NVL72. 72 Rubin GPUs and 36 Vera CPUs in one-third the size of the terrestrial rack, 100% solar power and radiator cooling, targeting LEO deployment in 2027. Why power and cooling, the physical bottleneck of inference infrastructure, determine the next frontier."
seo_title: "Kyber Galaxy: the NVIDIA-SpaceX space data center at one-third the size of NVL72"
seo_description: "NVIDIA's space data center Kyber Galaxy, announced at GTC Washington DC. A space-qualified version of the Vera Rubin NVL72 with 72 Rubin GPUs and 36 Vera CPUs redesigned to one-third the size of the terrestrial rack. 100% solar power, radiator cooling, 2027 launch."
date: 2026-12-04
last_modified_at: 2026-12-04
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "robot"
tags:
  - nvidia
  - kyber-galaxy
  - space-computing
  - vera-rubin
  - spacex
  - datacenter
  - ai-infrastructure
  - inference
categories:
  - news
canonical_url: "https://thakicloud.com/tech-blog/en/news/nvidia-kyber-galaxy-space-datacenter/"
---

Every inference request ultimately runs inside a data center. Grid power bills, water-cooling loops, the physical footprint of racks. Those three constraints have, until now, determined how much compute a company can run on the ground.

On December 1 (US time), at GTC Washington DC, Ian Buck, NVIDIA's vice president of hyperscale and high-performance computing, sent the same supercomputer to the sky. Kyber Galaxy, the space data center platform codesigned with SpaceX, is the Vera Rubin NVL72 shrunk to one-third the size of the terrestrial rack. 72 Rubin GPUs and 36 Vera CPUs, 100% solar power, and heat radiated into space through radiators. The first launch is planned for 2027.

This post is for infrastructure planners and technical decision-makers choosing where to put the next wave of inference capacity. The core conclusion up front: Kyber Galaxy is not a story about a new chip going to space. It is the result of re-engineering the physical constraints of the data center (power, cooling, and space) for a new environment, and it shows that the bottleneck of inference infrastructure is physics, not silicon.

{% include video id="RqZM1E16sDc" provider="youtube" %}
The official NVIDIA GTC Washington DC Spotlight Sessions livestream (2026-12-01).

![NVIDIA Kyber Galaxy title card](/assets/images/nvidia-kyber-galaxy-space-datacenter-fig-title-en.webp)
*NVIDIA Kyber Galaxy. A space data center that packs the same compute density as the terrestrial NVL72 into one-third the size.*

## A Supercomputer Shrunk to One-Third Its Size

First, what was actually announced. On December 1, at GTC Washington DC, NVIDIA unveiled the space computing platform "NVIDIA Space Computing," with the AI infrastructure Kyber Galaxy for orbital data centers at its core. The system was codesigned with SpaceX and is a space-qualified, dense, compact version of the Vera Rubin NVL72.

The Vera Rubin NVL72 is a rack-scale system that packs 72 GPUs into a single rack. The NVL72 name refers to the "Node 72" rack that bundles 72 GPUs into one. Kyber Galaxy also fits 72 Rubin GPUs and 36 Vera CPUs into "one accelerated system," with the GPUs inside the rack connected by the high-speed interconnect NVLink. The compute inside is the same as what runs in terrestrial data centers.

What changed is the container. The official release says "the same compute density as its terrestrial counterpart in one-third the size." NVIDIA separately redesigned the 18 compute trays inside the rack. A tray is a card-level module that carries the GPUs and power. To fit inside a launch vehicle payload, the trays were reorganized compactly, and the heavy cable assemblies that connected the trays were replaced by a single circuit-board-style midplane. NVIDIA calls this design cableless.

Space hardening is part of the redesign too. The official release lists radiation tolerance, single-event upset (SEU) recovery, and low-outgassing materials. An SEU is a phenomenon in which a cosmic radiation particle strikes a chip and flips a memory bit, and outgassing is the problem of materials in a vacuum environment emitting gas and contaminating other components. The design goal is to recover from errors even in a radiation environment, and for materials not to damage one another.

CNBC adds that the thermal, mechanical, and electrical systems were all redesigned. This is not a question of bolting a few chips onto a satellite. It is an entire rack-scale system, one that would sit in a data center, re-engineered to be a launch vehicle payload.

In a call with reporters, Ian Buck explained that Kyber Galaxy has to be small because it "has to work as the payload in a commercial launch" (CNBC).

![Terrestrial Vera Rubin NVL72 vs orbital Kyber Galaxy](/assets/images/nvidia-kyber-galaxy-space-datacenter-fig-arch-en.webp)
*Terrestrial Vera Rubin NVL72 and orbital Kyber Galaxy. Same GPU and CPU configuration, but power, cooling, and structure are redesigned for the constraints of space.*

## In Space, the Rules of Power and Cooling Change

The rules for the two elements that dominate data center costs are completely different in space. Power is 100% solar. Solar arrays on the satellite generate the current. Cooling uses liquid-cooling loops and deployable radiators. Because there is no surrounding air to shed heat into, the heat is emitted as infrared into the vacuum of space.

Ian Buck described the orbital computer as a system that "lets photons in through solar panels and sends photons out through the radiator," saying it is "entirely clean once in space" (NVIDIA blog). On the ground, power and cooling are costs you pay. In orbit, they become the physics of panels and radiators.

The economic premise is the launch vehicle. The official release lists full Starship reuse as a precondition. Musk has repeatedly argued that within a few years space will become the most economical place to put compute. The calculation is that full Starship reuse cuts the launch cost per kilogram of payload by an order of magnitude. Once mass becomes cheap, the data center's constraints move from "land, grid, and water" to "solar array area and radiator area."

In the call, Buck said that "running data centers in space means unlimited solar power and lots of room to scale," and that "new orbital data centers will add inference capacity to help meet the demand here on Earth." In other words, compute in orbit responds to inference demand from the ground, while Earth observation satellite data is processed close to its source. The use cases NVIDIA listed are disaster response, climate monitoring, geospatial research, and wildfire detection.

## A Software Base Shared With the Ground

The striking part is the software. The platform uses a single CUDA platform across terrestrial and orbital systems. On top of it sit the geospatial AI toolkit GeoNeMo and the CUDA-X libraries cuGeo and cuRF, and the inference stack is the same TensorRT-LLM and cuDNN as on the ground.

The official release positions Kyber Galaxy as "a reference architecture for space-qualified NVIDIA systems." In this structure, partners provide the spacecraft, solar arrays, cooling, communications, and launch operations, while NVIDIA provides the accelerated computing system. The ecosystem on the product page is not limited to SpaceX. Planet Labs, Kepler Communications, Cowboy Space, EnduroSat, and Firefly Aerospace have already put NVIDIA's embedded AI modules, Jetson and IGX Thor, into satellites and spacecraft.

The tie-in with SpaceX is not new either. On August 24, SpaceXAI announced that it would adopt Vera CPUs to accelerate agentic AI and is developing a first-generation Starmind AI satellite based on an optimized Vera Rubin NVL72 rack-scale system. The Vera CPU itself has 88 NVIDIA-designed Olympus cores, delivers up to 1.2TB/s of memory bandwidth with LPDDR5X, and is up to 1.8x faster than x86 CPUs on agentic AI and data processing workloads.

Separately from the data-center-class Kyber Galaxy, NVIDIA positions embedded modules for onboard processing on the satellites themselves. Jetson Orin handles vision, navigation, and sensor data, and IGX Thor handles real-time reasoning and remote sensing. A single CUDA software base spans from data-center-class systems in orbit down to the sensor layer of individual satellites.

One line from the product page is worth quoting: "Only processed insights, not raw data, are sent to ground stations." The satellite processes the sensor data it collects on the spot and sends down only the results. This cuts downlink cost and latency at the same time.

![Inputs and outputs of Kyber Galaxy](/assets/images/nvidia-kyber-galaxy-space-datacenter-fig-io-en.webp)
*Inputs and outputs of Kyber Galaxy. Inference requests from Earth and satellite sensor data go in, and only inference results and pre-processed insights are sent to ground stations.*

## Terrestrial Data Center vs Space Data Center, in One Table

| | Terrestrial data center | Space data center (Kyber Galaxy) |
|---|---|---|
| Power | ✅ Grid power. Mature and abundant, but costs and constraints are on the ground | ✅ 100% solar. Unlimited, but limited by array area |
| Cooling | ✅ Water cooling. Mature, but water use and heat management are costs | ⚠️ Radiators. No water, but limited by panel area |
| Scalability | ⚠️ Land, power, and permitting constraints; a visible physical ceiling | ✅ Room to scale. But launch capacity is the ceiling |
| Latency | ✅ Millisecond-level local connectivity | ⚠️ Physical round-trip latency via LEO; mitigated by on-satellite processing |
| Maturity | ✅ In production. Vera Rubin shipping over 1,000 racks a month | ⚠️ First launch in 2027; still at the planning stage |

LEO (low Earth orbit) in the table is the low orbit a few hundred km up, where a satellite circles the Earth roughly every 90 minutes. Kyber Galaxy's target deployment is also LEO.

## The Bottleneck Is Not Silicon, It's Power Plus Cooling

ThakiCloud reads this news through the lens of the physical constraints of inference infrastructure. At the same GTC event, NVIDIA said Vera Rubin delivers "10x more tokens per megawatt" than the previous-generation Grace Blackwell. That means the unit of competition between accelerated computing systems is shifting from "how many chips" to "compute per unit of power."

For customers of ThakiCloud's AI platform Metis, this is not someone else's story. Whether on-prem, sovereign, or self-hosted, the ceiling on inference capacity is not the number of GPUs but the power and cooling capacity of the data center. Metis serves the same model per customer environment on top of Kubernetes with a Kueue GPU queue, and the efficiency that determines the operating cost of that configuration is precisely tokens per megawatt. Kyber Galaxy can be read as the first case where the same physical constraint, power, was solved in an entirely different form.

One step further leads to the economics of agent work. NVIDIA itself frames the orbital data centers as adding inference capacity "to meet the demand here on Earth." The execution scope of agent work is determined by the marginal cost of inference capacity. If the marginal cost of capacity falls with new power sources and more efficient racks, the scale of the agent work you can run changes. That is the angle at which Paxis, ThakiCloud's Agent-Native Cloud, looks at this news.

## Questions That Remain Before Launch

The biggest variable is maturity. The newsroom release itself carries the caveat that availability is "when-and-if," and the first launch in 2027 is a plan, not a fact. SpaceX's Starmind constellation (reportedly up to one million satellites) is also at the planning stage.

Launch capacity is the precondition. If full Starship reuse does not bring down the cost per kilogram of payload, "room to scale" stays in theory.

Radiation tolerance is a design goal, not a track record. SEU recovery and low-outgassing materials are items that must be proven through long-term operation in the actual radiation environment of LEO, and no reliability data exists yet.

Maintenance is the more realistic problem. On the ground, a failed tray is simply swapped out. How a failed tray, a degraded radiator, or a damaged solar panel would be handled in orbit is not addressed anywhere in the current releases. Space debris and orbital collision risk are also mentioned in the reporting.

The financial structure is worth watching too. CNBC, citing the Financial Times, reported that lenders on a roughly $40 billion GPU debt deal for SpaceX are seeking protections against GPU collateral being sent into space. The asset securing the loan and the place where that asset will sit no longer share the same map.

## In Closing

Kyber Galaxy is a signal that the frontier of compute capacity is beginning to be decided in a new environment. What came out on December 1 is a system that packs the same 72 Rubin GPUs and 36 Vera CPUs into one-third the size and, with 100% solar power and radiator cooling, plans to ride a Starmind satellite in 2027.

There is one thing to leave with the reader. When you plan the next inference capacity, do not look only at GPU specs. The real ceiling is the power, cooling, and space constraints of the data center, and the space option is the first concrete candidate for solving those constraints in a different form. The first choice right now is still the ground, but from 2027 onward, space gets a seat on the options list. The next capacity decision is not a chip choice. It is a physics problem.

## Sources

- [NVIDIA Newsroom: NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership with SpaceX (2026-12-01)](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)
- [NVIDIA Space Computing product page](https://www.nvidia.com/en-us/edge-computing/space-computing/)
- [NVIDIA Blog: Ian Buck's GTC Washington DC recap (2026-12-01)](https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/)
- [CNBC: Nvidia Kyber Galaxy space AI system to launch with SpaceX (2026-12-01)](https://cnbc.com/2026/12/01/nvidia-kyber-galaxy-spacex-space.html)
- [Engadget: NVIDIA's Kyber Galaxy GPUs are designed for Elon Musk's orbiting AI data centers (2026-12-02)](https://www.engadget.com/2331927/nvidias-kyber-galaxy-gpus-are-designed-for-elons-orbiting-ai-data-centers/)
- [NVIDIA Newsroom: SpaceXAI Adopts NVIDIA Vera CPU to Accelerate Agentic AI at Massive Scale (2026-08-24)](https://nvidianews.nvidia.com/news/spacexai-adopts-nvidia-vera-cpu-to-accelerate-agentic-ai-at-massive-scale)
- [cb_doge X post: Kyber Galaxy details (2026-12-01)](https://x.com/cb_doge/status/2127859649085104336)
- [cb_doge X post: Kyber Galaxy video (2026-12-01)](https://x.com/cb_doge/status/2127863012442902609)
