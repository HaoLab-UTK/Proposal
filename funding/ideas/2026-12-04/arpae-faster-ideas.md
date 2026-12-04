# ARPA-E FASTER (DE-FOA-0003642): past winners and proposal ideas for Hao Lab

Research notes for the 2026-12-04 scan, written under the "Funding Idea
Rule" in [CLAUDE.md](../../../CLAUDE.md). Call: ARPA-E "Frontier Advancement in
Scalable Technologies for Energy Resilience (FASTER)", DE-FOA-0003642,
[Grants.gov opportunity 364330](https://www.grants.gov/search-results-detail/364330);
applications go through DOE eXCHANGE. "Why us" claims use only facts in
[talent-pool/labs/hao-lab.md](../../../talent-pool/labs/hao-lab.md) and
[talent-pool/resources/hao-lab/](../../../talent-pool/resources/hao-lab/).
No contact details appear here. The pre-submission inbox is called "the FASTER
program mailbox" and the contracting inbox "the ARPA-E Grants Officer
mailbox".

## Q1. Past winners: what ARPA-E funded in its closest earlier exploratory and open rounds

### Takeaway
FASTER is new, but it is the third version of a standing ARPA-E mechanism.
**IDEAS** (59 awards, median about $494K) came first, then **SPARKS**
(rolling, 2023-11-07 to 2026-04-28, the same $500K / 18-month terms). Almost
all past exploratory awards were hardware or materials proofs of concept. A
small minority (about 6 of 59 IDEAS awards) were analysis, data or
optimization projects, such as NYU's "Grid Dynamics from City Light" ($486K)
and Bigwood's "Global-Optimal Power Flow" ($421K). ARPA-E has funded grid
risk and resilience analytics only through larger focused or OPEN awards
($2.2M-$5M): PERFORM, OPEN 2018 HADREC, and Vision OPEN 2024 DynaGridFM. None
of the 1,712 ARPA-E project records scanned here covers data center
flexibility for grid resilience, wildfire-grid risk, drought or heat derating,
or large-load siting. So the lane is open, but a Hao Lab analysis-type
proposal would be an unusual FASTER award. It has to read as a new
capability with hard numerical targets, not as a study.

### Cited Findings
**What FASTER replaces**
- FASTER "builds on" ARPA-E's earlier exploratory initiative SPARKS. That was a rolling solicitation issued 2023-11-07 and closed 2026-04-28, with about $10M a year, a $500K federal ceiling, 18 months and 20% cost share for large businesses. SPARKS required a 4-page concept paper and long pre-engagement with program directors; FASTER drops both ("Don't get biased by the way we think about it. Surprise us." — Cory Phillips). — [POWER, 2026-12-02](https://powermag.com/exclusive-arpa-e-launches-faster-to-accelerate-the-discovery-of-breakthrough-energy-technologies)
- ARPA-E "deliberately refrained from providing illustrative project concepts for FASTER". ARPA-E research fellows will act as a "front screen". The falsifiable-hypothesis nonresponsiveness clause "did not appear in SPARKS" but is in IGNIITE 2026 and UNLOCK. — [POWER](https://powermag.com/exclusive-arpa-e-launches-faster-to-accelerate-the-discovery-of-breakthrough-energy-technologies)
- The director names fusion, fission/microreactors and large-scale geothermal as known priorities, and also "alternatives to critical minerals and improve efficiencies across power generation and transmission". Typical ARPA-E projects get $2M-$5M; "We don't expect this $500,000 award to be able to take something all the way to a private company". FASTER results may "inform the development of entirely new research programs" or seed OPEN proposals. — [POWER](https://powermag.com/exclusive-arpa-e-launches-faster-to-accelerate-the-discovery-of-breakthrough-energy-technologies)
- The SPARKS program record describes the same purpose as FASTER ("analyses or exploratory research that provides ARPA-E with information useful for the subsequent development of focused technology programs") and lists `project_count: 5`. — [ARPA-E JSON API, SPARKS node 102](https://arpa-e.energy.gov/programs-and-initiatives/view-all-programs/sparks) (the page is a JavaScript app; read through `arpa-e.energy.gov/jsonapi/custom/node?filter[nid]=102`)

**SPARKS awards listed by ARPA-E** (all from the ARPA-E project index API, `arpa-e.energy.gov/jsonapi/custom/index/project`)
- University of Pittsburgh, "Active, Virtual And resistive Transformers for T&D systems (AVATAR)", $499,992, 2025-07-09 to 2027-01-08, contact Prof. Fang Peng. Project description: "coming soon". This is the only grid SPARKS award, and it is hardware. — [ARPA-E project](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/active-virtual-and-resistive-transformers-transmission-and-distribution-td-systems-and-resources-avatar)
- Lithios, advanced lithium extraction, $499,320; Fuceltech, diode laser pumps for inertial fusion, $499,999; Mana Battery, anode-free sodium batteries, listed at $1,300,000; an ultra-stable barocaloric refrigerant project (selected, no organization or amount listed). — [ARPA-E project index](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects)

**IDEAS (the earlier version of the same mechanism)**
- 59 IDEAS awards in the index: median $493,942 (range $200K-$550K); 33 university-led, 1 national lab, 25 companies. Most are hardware or materials. Analysis, data and optimization exceptions: "Grid Dynamics from City Light" (NYU, $486,284; remote sensing of city-level energy use from skyline imaging; 2018-01 to 2019-05), "Global-Optimal Power Flow (G-OPF)" (Bigwood Systems, $420,723), "Feasibility Analysis of Electric Roadways" (Utah State, $496,446), "Visualizing Energy Data" (Otherlab, $445,906), "Home Generator Benchmarking Program" (Oregon State, $488,061). UT Knoxville held one IDEAS award ("Reversible Air Batteries", $500,000). — [NYU project](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/grid-dynamics-city-light); [G-OPF](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/global-optimal-power-flow-g-opf); [Electric roadways](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/feasibility-analysis-electric-roadways); [Visualizing Energy Data](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/visualizing-energy-data); [Home generator benchmarking](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/home-generator-benchmarking-program)

**IGNIITE ($500K early-career awards, same size as FASTER)**
- 23 IGNIITE 2024 and 18 IGNIITE 2025 awards in the index, almost all materials, chemistry, power electronics or storage. The only data center award is MIT's "Negative Capacitance Electrostatic Energy Storage Technology for Powering Data Centers" ($500,000; Assistant Professor Suraj Cheema). IGNIITE 2026 was issued 2026-04-23 (about $10M, up to $500K). — [ARPA-E project](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/negative-capacitance-electrostatic-energy-storage-technology-powering-data-centers); [POWER](https://powermag.com/exclusive-arpa-e-launches-faster-to-accelerate-the-discovery-of-breakthrough-energy-technologies)

**Exploratory Topics with an analysis character**
- Princeton (Dr. Jesse Jenkins), "Electricity System Capacity Expansion and Operational Modeling for Evaluation and Optimization of Flexible Carbon Capture and Sequestration Systems", $1,084,780, 2020-07 to 2025-06. The project extends the GenX planning model to map the "design space" of cost and performance for CCS plants. — [ARPA-E project](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/electricity-system-capacity-expansion-and-operational-modeling-evaluation-and-optimization-flexible-carbon-capture-and-sequestration-systems)

**ARPA-E grid risk and resilience awards (the closest prior topics; all larger than FASTER)**
- PERFORM (12 projects, 2020 starts, $2.2M-$3.7M): Georgia Tech "Risk-Aware Market Clearing (RAMC)", Prof. Pascal Van Hentenryck, $3,723,878. It addresses "stochasticity in generation, load, flow interchanges ... and extreme weather" with machine learning, sampling and optimization. — [ARPA-E](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/risk-aware-market-clearing-power-systems-ramc)
- PERFORM: Columbia, Prof. Daniel Bienstock, $2,511,023: a risk dashboard built on "stress-testing statistical factor models" for ISOs. — [ARPA-E](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/risk-aware-power-system-control-dispatch-and-market-incentives)
- PERFORM: Duke GRACE, Prof. Dalia Patino-Echeverri, $2,435,325; Princeton, Prof. Rene Carmona, $3,500,000; Boston University NewRAMP, Prof. Michael Caramanis, $3,249,935; Lehigh, Prof. Alberto J. Lamadrid L., $2,500,623; NREL, Michael Blonsky, $3,408,525. — [GRACE](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/grid-thats-risk-aware-clean-electricity-grace); [Princeton](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/stochastic-models-indices-optimization-algorithms-pricing-hedging-reliability-risks-modern-power-grids); [BU](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/new-risk-assessment-and-management-paradigm-newramp-electricity-markets); [Lehigh](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/application-banking-scoring-and-rating-coherent-risk-measures-electricity-systems); [NREL](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/integrated-paradigm-management-delivery-risk-electricity-markets-batteries-insurance-and-beyond)
- OPEN 2018: PNNL "HADREC" deep-reinforcement-learning emergency control "to Enhance Power Grid Resilience in Stochastic Environment", $3,500,000 (targets: "reduce action time sixtyfold and system recovery time by at least 10%"); University of Minnesota "Rapidly Viable and Sustained Grid", $3,861,494; University of Michigan (Prof. Johanna Mathieu) load coordination at scale, $2,900,000; PingThings "National Infrastructure for AI on the Grid", $5,000,000. — [HADREC](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/high-performance-adaptive-deep-reinforcement-learning-based-real-time-emergency-control-hadrec-enhance-power-grid-resilience-stochastic-environment); [UMN](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/rapidly-viable-and-sustained-grid); [Michigan](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/overcoming-technical-challenges-coordinating-distributed-load-resources-scale); [PingThings](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/national-infrastructure-artificial-intelligence-grid)
- OPEN 2021: NC State "Microgrid Control/Coordination Co-Design (MicroC3)", Prof. Srdjan Lukic, $4,828,980. Vision OPEN 2024 (37 awards with amounts, median about $3.0M): GE Vernova "Dynamic Grid Foundation Model-based Rapid Decision Support" (DynaGridFM), $3,431,271, 2026-07 to 2028-07. It uses "generative super intelligence, time-series modeling, and graph neural networks" to "predict violations and identify mitigation plans" for grid operators. ORNL "High Efficiency, Resilient Transformers", $3,150,000. — [MicroC3](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/microgrid-controlcoordination-co-design-microc3); [DynaGridFM](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/dynamic-grid-foundation-model-based-rapid-decision-support-fully-dynamic-grid); [ORNL transformers](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/high-efficiency-resilient-transformers-next-generation-power-distribution-systems)
- OPEN 2015: UT Knoxville "Smart and Flexible Microgrid", Prof. Fei (Fred) Wang, $3,395,218, 2016-06 to 2021-12. — [ARPA-E](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/smart-and-flexible-microgrid)
- A keyword scan of the 1,712 project titles in the index (data center, wildfire, drought, heat wave, flood, siting, large load, resilience, hazard) found data center projects only as hardware: photonics (ENLITENED), power delivery (CIRCUITS, UC Berkeley, $1,223,888), cooling (OPEN 2018 Stanford, $1,298,588), the MIT capacitor above, and Finwave GaN. Resilience projects are hardware (GOPHURRS undergrounding, DC-GRIDS HVDC) or the PERFORM/OPEN analytics above. No ARPA-E project title combines grid resilience with hydro-climate hazards or large-load flexibility. — [ARPA-E project index](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects)

**Other DOE work in the same space (counts for FASTER's "distinct from other DOE offices" test)**
- DOE Genesis Mission selected an ASU-led project (lead: Karen Fisher-Vanden, School of Sustainability) for an AI planning tool that will "rapidly assess thousands of scenarios of changing energy demands, new technology integration, extreme weather and more" and identify "the most critical scenarios for maintaining electrical grid reliability". — [ASU News, 2026-07-22](https://news.asu.edu/20260722-science-and-technology-asu-awarded-doe-genesis-mission-grant-electrical-grid-reliability)
- DOE Office of Electricity, "Microgrids R&D Strategic Plan, Topic 7 – Small Nuclear Reactors in Future Microgrids" (draft, March 2026) has a section "Advanced reactor flexibility and black start" and discusses data centers as a load class. — [DOE](https://www.energy.gov/documents/microgrid-rd-strategic-plan-topic-7-small-nuclear-reactors-future-microgrids)
- PNNL "GridCoPilot for Thermal Events" (2026): an LLM-to-SQL platform for heatwave and coldwave grid reliability analysis on a NERC-region event library joined to county meteorology. — [PNNL](https://www.pnnl.gov/publications/gridcopilot-thermal-events-llm-based-platform-power-grid-reliability-analysis)

### Inferences
- **Common traits of past winners.** (i) A named new capability with a quantitative target against an incumbent: HADREC "sixtyfold" faster action; G-OPF global optimality; PERFORM "far superior to current practice, as measured on metrics". (ii) For analysis awards, a clear claim that the analysis sizes an opportunity ARPA-E could build a program around. Jenkins' design-space mapping for flexible CCS is the clearest case, and it overlapped in time with ARPA-E's flexible-CCS program (inference). (iii) Teams with a record in the exact technical area. Grid analytics awards went to power-systems or operations-research leads (Van Hentenryck, Bienstock, Patino-Echeverri, Mathieu) or a national lab, usually with an ISO or utility partner. (iv) Award size matched scope. The $500K exploratory awards were single-question proofs of concept, not platforms.
- **Why they were likely selected:** high technical risk, a falsifiable performance target, and a clear path to a user (operators, utilities). In the 2026 NOFO, ARPA-E adds "hypothesis-driven research ... with explicitly defined, measurable criteria, supported by solid experimental designs and statistical methods" as a responsiveness gate.
- **What this means for Hao Lab.** (a) Frame the proposal as a computational capability that bends a cost or performance curve (for example, compute needed to find grid-breaking compound events), not as a hazard study. (b) Lead with numbers and a benchmark against the incumbent. (c) Add a credible power-systems or ORNL grid person to the team: team quality is 30% of the score, and the PI has no power-systems record. (d) Keep the hydro-climate physics as the differentiator. No ARPA-E grid award links physically consistent compound hydro-climate extremes to asset derating.
- Hardware-heavy precedent means an analysis-type proposal must argue explicitly why it gives "information useful for subsequent development of focused technology programs" (NOFO I.C).

### Gaps
- ARPA-E's HTML pages are a JavaScript app. Program and project data came from the site's own JSON API (`/jsonapi/custom/index/project`, `/jsonapi/custom/node`). The index reported 1,762 projects; 1,712 were parsed (one page may have been dropped). COOLERCHIPS did not appear under that program name, so its data center cooling awards were not checked here.
- SPARKS lists only 5 projects; whether ARPA-E made more SPARKS awards that are not yet in the index is unknown. No SPARKS or FASTER selection statistics or success rates are public.
- **"STRONG-DS" (DE-FOA-0003643)**, an ARPA-E NOFO that the 2026-12-01 scan saw as "Not Published" in eXCHANGE, could not be identified by web search or on Grants.gov (only SCALEUP Ready and FASTER are listed as posted or forecast for DOE-ARPAE). If it turns out to be a focused program on data systems or grid resilience, FASTER ideas in that area become nonresponsive ("concept in areas already being explored by current or planned ARPA-E NOFOs"). Recheck before submitting.
- The OPEN 2024 selection list was read from the project index only (program label "Vision OPEN 2024"); the announcement page was not opened.

## Q2. Candidate ideas (Hao Lab lead or co-lead), screening, and full evaluations

### Takeaway
Ten ideas were screened. **FA2 is the one to pursue:** a hazard-conditioned
generative stress-testing engine that finds grid-breaking compound
heat-drought-wildfire events at a small fraction of brute-force compute,
linked to physically based asset derating and AI large-load demand. It is the
only idea that (a) states an ARPA-E-style performance target, a speedup in
finding rare, high-impact scenarios with tested tail fidelity, (b) has no
match in ARPA-E's portfolio, and (c) rests on the PI's strongest assets:
compound-extreme indicators, heatwave and flash-drought hydrology, E3SM-RRM
work with ORNL, the wildfire-grid review, and the lab's data center models.
**FA1** (resilience value of AI large-load flexibility under compound derates)
should be FA2's demonstration case, not a separate proposal, because it
collides with tracked NSF EPCL P1. **FA3** (SMR-data center campus as a
black-start or resilience asset) is Revise and hold: DOE's Office of
Electricity already plans this area, and it overlaps ORAU Powe PW1 and the
funded USGS 104b project. The rest are Drop, or tasks inside FA2.

### Cited Findings
**Call requirements that drive screening** (NOFO text, read in full from the DE-FOA-0003642 PDF; [Grants.gov 364330](https://www.grants.gov/search-results-detail/364330))
- Purpose: "analyses or exploratory research that provides ARPA-E with useful information for subsequent development of focused technology programs", or proof-of-concept research. Concepts must not be "covered by ARPA-E open focused NOFOs" and must not be "incremental improvements over existing technology" (Basic Information; I.C).
- Areas of interest include "Resilience, reliability, and security of energy infrastructure" and "Advanced nuclear" (I.D). "Concepts spanning multiple disciplinary boundaries are encouraged" (I.D).
- Nonresponsive if: "not scientifically distinct from other projects supported by Federal agencies"; "basic research aimed solely at discovery"; "incremental improvements"; "not transformational"; not "scalable such that they could be disruptive"; "not distinct ... from activities currently supported by or actively under consideration for funding by any other office within DOE" or by "other government agencies or the private sector"; or lacking "hypothesis-driven research articulating clear, falsifiable hypotheses with explicitly defined, measurable criteria, supported by solid experimental designs and statistical methods" (V.A.1).
- Review: Impact 30% (transformational, state of the art, "awareness of competing commercial and emerging technologies", a lab-to-market strategy); Merit 30% (deliverables, feasibility "based on preliminary data", risk mitigation); Team 30% ("prior experience that demonstrates an ability to perform R&D of similar risk and complexity"); Management 10% (V.B.1). Policy factors include portfolio balance by discipline, organization type and region; "Low Likelihood of Other Sources of Funding"; and "Avoids duplication and overlap with other publicly or privately funded projects" (V.C).
- Federal share ≤ $500,000; 18 months; no cost share for IHEs or FFRDCs; FFRDCs may join or lead a team but not apply alone; TVA is named as a federal instrumentality ARPA-E can fund through an agreement consistent with its sponsoring agreement (Basic Information; II.A.2; II.D.1; VI.D.2).
- At least 5% of federal funds go to Technology Transfer and Outreach (I.F.8). Selected software projects may need a software Commercialization Plan and reporting (VII.C.2). The technical volume is 10 pages, plus a 1-page executive summary and a cover page (IV.D). Applicants must disclose any use of generative "Super Intelligence" in preparing the application (IV.F).
- Optional pre-submission engagement through the FASTER program mailbox: answers of ≤200 words to 5 questions (problem; why it is unsolved; what is new and why now; metrics; deliverables). Engagement does not affect review (IV.B). Full applications are due 9:30 AM ET, 2027-02-02; questions to the Grants Officer by 2027-01-21; selections about April 2027; awards about August 2027.

**Closest existing work for the candidate ideas**
- EPRI authors Nils Johnson, Geoff Blanford and John E.T. Bistline used a 16-region national model co-optimizing hourly generation and load curtailment. They found "50 GW can be served while curtailing less than 0.1% of its annual energy", but "most regions require curtailment deeper than 90% in at least one hour", and "announced data center locations are not aligned with modeled headroom". The model uses weather-blind headroom: no hydro-climate derating. — [arXiv 2611.00462 (submitted 2026-10-30)](https://arxiv.org/abs/2611.00462)
- LBNL (Granderson et al., 2026, *The Bridge*) lists four routes to data center flexibility: computational load flexibility, facility infrastructure flexibility, storage and on-site generation. The work is funded by DOE's Office of Critical Minerals and Energy Innovation. — [LBNL PDF](https://eta-publications.lbl.gov/sites/default/files/2026-07/integrading_ai_data_centers_with_the_power_grid.pdf)
- Duke Nicholas Institute, "Rethinking Load Growth" (data center flexibility headroom) — [Duke PDF](https://nicholasinstitute.duke.edu/sites/default/files/publications/rethinking-load-growth.pdf) (download returned a bot-check page; figures not verified here). A search summary also reports an MIT CEEPR working paper finding that data center load shifting is time-constrained and region-dependent — [MIT CEEPR WP 2025-14](https://ceepr.mit.edu/wp-content/uploads/2025/07/MIT-CEEPR-WP-2025-14.pdf) (not opened).
- Generative compound-event sampling: an EGU 2026 abstract on generative deep learning for synthetic hot-dry compound extremes ([EGU26-22138](https://meetingorganizer.copernicus.org/EGU26/EGU26-22138.html), page opened but abstract text not extracted); a Brookhaven project on statistical sampling of extreme temperature and wind scenarios for grid planning ([BNL](https://www.bnl.gov/compsci/mathematics/ml/extreme-weather.php), search snippet only); and an EPRI presentation warning "AI can sample rare events — but are the joint statistics right?" ([EPRI](https://restservice.epri.com/publicattachment/98532), search snippet only).
- Thermoelectric drought risk: Sean Turner (then at PNNL) co-authored a multi-reservoir model "projecting drought impacts on thermoelectric disruption risk" in ERCOT, covering 30 reservoirs that cool about two-thirds of the region's thermoelectric capacity. At ORNL Turner leads a "TVA AI Testbed" that uses deep learning on how rising water temperatures affect TVA hydropower and nuclear operations. — [PNNL publication](https://www.pnnl.gov/publications/multi-reservoir-model-projecting-drought-impacts-thermoelectric-disruption-risk-across); [ORNL news](https://www.ornl.gov/news/sean-turner-using-ai-bridge-river-models-power-grid-operations) (ORNL pages returned 403 to curl; details are from search snippets)
- SMR and islanded data centers: an INL case study modeled a 250 MWe islanded data center and found SMRs more economic than large reactors; INL staff note "It's not as easy as just connecting a nuclear reactor to a data center". — [INL digital library](https://inldigitallibrary.inl.gov/sites/sti/sti/Sort_123924.pdf) (search snippet; not opened); [DOE OE Topic 7](https://www.energy.gov/documents/microgrid-rd-strategic-plan-topic-7-small-nuclear-reactors-future-microgrids) (opened)
- Large-load tariff and interconnection data: SEPA's Database of Emerging Large Load Tariffs (77 tariffs pending or in place in 36 states, per Utility Dive), Halcyon's Large Load Tariff Tracker (LBNL's 55-tariff sample), LBNL's *Queued Up 2026* project-level dataset, and a PNNL framework for streamlining large-load interconnection assessment. — [Utility Dive](https://www.utilitydive.com/news/large-load-tariffs-proliferate-as-states-take-more-active-role-in-data-cent/816184/); [LBNL rate designs for large loads](https://eta-publications.lbl.gov/sites/default/files/2026-08/rate_designs_large_loads_2026.08.10.pdf); [Queued Up 2026](https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf); [PNNL](https://www.pnnl.gov/publications/framework-streamlining-large-load-interconnection-assessment-current-practices-and) (search results; not opened)
- Wildfire-grid in the Southeast: Entergy's wildfire risk document notes that drought and wildfires "have not been common in most areas across Entergy's service territory", but recent record heat and drought have changed that, and Entergy monitors drought, red-flag warnings, humidity and wind. — [Entergy](https://www.entergy.com/wp-content/uploads/Wildfire-Risk-Management.pdf) (search snippet). No study tying flash drought to Southeastern power-line ignition or PSPS was found.
- NSF Award API keyword checks ("data center" with flexibility/heat or drought; wildfire + "power line" + drought; "compound" + "power grid" + "stress test"; "small modular reactor" + "data center") returned no matching award titles. The API matches loosely, and the exact-phrase queries returned zero. — [NSF Award API](https://api.nsf.gov/services/v1/awards.json?keyword=%22small%20modular%20reactor%22%20%22data%20center%22)

### Inferences

#### Tracked ideas this call must not duplicate
From [summaries/2026-10.md](../../summaries/2026-10.md), [summaries/2026-11.md](../../summaries/2026-11.md) and [2026-11-25.md](../../2026-11-25.md):
NSF ECCS EPCL **P1** (hydro-climate-conditioned large-load hosting capacity
and flexibility envelopes; its Thrust 1 builds regime-conditioned scenarios of
load, river temperature and flow, and plant derates) and **P2** (Stackelberg
tariff and interconnection design); CMMI **C1** (siting under endogenous
rules), **C2** (compound heat-drought system-of-systems resilience, held) and
**C3** (text-to-constraint uncertainty); CAREER **K1** (multi-decade siting
under compound extremes); CBET **E1**; DOE BER **B1** (E3SM-RRM water
availability for energy expansion); NOAA CPO **N1** (interpretable SI/ML
thresholds for heat-driven cascades in the Tennessee Valley energy-water
system, due 2027-02-09); ORAU Powe **PW1** (mineral-constrained SMR
deployment for data centers) and **PW2**; USGS Powell **PC1**/**PC3**; SERDP
**S2**; Sloan **SL1**/**SL9**; ISSE seed **IS1** (compound flash
drought-heatwave stress on Tennessee Valley energy-water systems, Hao PI) and
**IS2** (transmission reliability of AI large loads under extremes, Kai Sun
PI, Hao co-PI), both due 2026-12-09. Funded projects that bound scope: USGS
104b TDEC (data center + SMR withdrawals and thermal discharges), ISSE local
footprint, FFAR flash drought/flood tool, DOE/ORNL boreal-temperate
vulnerability.

#### Screening of all candidate ideas

| # | Idea (2-4 lines) | Angle | Verdict |
|---|---|---|---|
| FA1 | **Compute as a resilience resource in river-cooled grids.** Quantify how much firm capacity weather-aware AI-load flexibility (pause, shift, geo-migrate) can replace during compound heat-drought derates, against EPRI's weather-blind headroom estimates, and set targets for a future "resilience-grade flexible load" program. | Power systems analysis; large loads; program sizing | **Revise**: run as FA2's demonstration case. As a standalone it is too close to EPCL P1 and IS2. |
| FA2 | **Hazard-conditioned generative stress-testing engine.** A physically constrained generator of compound heat-drought-fire-weather seasons (trained on observations and E3SM-RRM output), linked to asset derate functions and a learned grid-impact surrogate, that finds the top-1% grid-breaking events at ≤5% of brute-force compute with tested tail fidelity. | AI + Earth system modeling + optimization; national scalability | **Pursue (lead)** |
| FA3 | **SMR-data center campus as a resilience hub.** Can a co-located SMR + flexible AI campus give black-start or islanded support to critical regional load during compound-hazard outages instead of becoming a fragile island? Sizing and control-envelope analysis. | Advanced nuclear + resilience | **Revise (hold)**: DOE OE Topic 7 covers "advanced reactor flexibility and black start"; overlaps PW1 and the 104b grant; needs nuclear and power co-leads |
| FA4 | **Flash-drought early warning for wildfire risk on power lines in the humid East.** Satellite ET and soil-moisture flash-drought signals as a 1-3-week lead indicator of ignition and outage risk near lines; PSPS and recloser policy optimization. | Remote sensing + decision support; wildfire-grid | **Revise**: becomes FA2's fire-weather module; standalone reads as forecasting science (nonresponsive risk) and overlaps SERDP S2 and Powell PC3 |
| FA5 | **Rules-to-constraints compiler.** LLM extraction of large-load tariffs, interconnection procedures and moratoria into machine-readable optimization constraints with provenance. | NLP + policy | **Drop**: incremental against the SEPA and Halcyon databases and LBNL/PNNL reviews; duplicates C3 and P2's extraction pipeline |
| FA6 | **Thermal-visual robotic inspection to estimate real-time substation thermal headroom during heat waves.** Infrared + LiDAR digital twin feeding dynamic transformer ratings. | Computer vision, robotics | **Drop**: no equipment or utility test bed in the talent pool; Shi Jin starts Spring 2027; commercial inspection drones compete |
| FA7 | **Geo-distributed AI workload migration as "virtual transmission"** during regional hazards. | Computing systems | **Drop**: pre-empted (E4 was dropped earlier for an NSF DESC award and 2026 preprints) |
| FA8 | **Remote-sensing and computer-vision inventory of data center cooling and backup generation** for resilience screening. | Computer vision + geospatial | **Drop as standalone**: a data layer only (U3 precedent) |
| FA9 | **Resilience-aware large-load siting:** place loads where their flexibility has the highest resilience value. | Optimization | **Drop**: duplicates C1/K1/P1 |
| FA10 | **River-temperature-aware co-scheduling of AI compute and river-cooled generation** to avoid thermal derates and discharge-limit violations during heat waves. | Operations + hydrology | **Revise**: one scenario family inside FA2/FA1; standalone overlaps the 104b thermal-discharge scope and N1 |

#### FA2. Finding the grid-breaking weather before it happens: a hazard-conditioned generative stress-testing engine for energy infrastructure under compound extremes — Pursue

**Call.** ARPA-E FASTER (DE-FOA-0003642); DOE area "Resilience,
reliability, and security of energy infrastructure"; framed as an
exploratory proof of concept that tells ARPA-E whether a focused program on
"physics-constrained AI stress testing for a load-growth grid" is warranted.

**Team (talent pool names only, plus partner types).** Yuefeng Hao (PI;
compound heat and flash-drought definitions, hazard-to-derate links,
E3SM-RRM and remote-sensing data). Yifan Gao (scenario-based and robust
optimization; learning-assisted screening of candidate scenarios). Shi Jin
(from Spring 2027: optimization and computer-vision/ML pipelines;
diffusion-model workflow experience). ORNL as a team member through a Field
Work Proposal: Earth-system and river-temperature partners (candidates:
Jiafu Mao, registry; Sean Turner, new). A power-systems co-PI is required,
from UT Knoxville CURENT or ORNL (candidates in the collaborator notes; none
contacted). A utility advisor (TVA or EPB; letter only). Nobody has agreed to
anything.

**Research question and approach.** Resource-adequacy and transmission
studies usually stress the grid with a few historical weather years. That
undersamples compound events in which heat raises demand, drought and warm
rivers derate thermoelectric and hydro units, fire weather forces line
de-energization, and new AI campuses add inflexible load, all at once and
across one river basin. Can a physics-constrained generative sampler find
these grid-breaking events far more cheaply than brute force, without
distorting their joint statistics?
1. *Hazard generator (months 1-8).* Train a conditional generative model
   (diffusion or normalizing-flow class) on daily fields of air temperature,
   humidity, soil moisture and ET-based flash-drought indices, streamflow and
   river-temperature proxies, and fire-weather indices for the Tennessee
   Valley and one contrasting region. Sources: reanalysis and observations,
   plus existing E3SM-RRM output (no new BER runs). Constrain it with
   compound-event indicators from the PI's CIVE framework and heatwave and
   flash-drought definitions. Add importance sampling toward high-impact
   tails.
2. *Hazard-to-asset translation (months 3-10).* Derate functions for
   river-cooled thermal units (intake temperature, discharge-temperature and
   flow limits), hydro (low flow), line ampacity (air temperature, wind), and
   fire-weather de-energization; large-load demand including AI campus
   cooling load. Only published or public relations are used. The 104b grant
   handles facility withdrawal and discharge decisions; FA2 uses limits as
   constraints only.
3. *Impact surrogate and search (months 6-15).* AC or DC power-flow and
   resource-adequacy evaluation on public synthetic grids, including a
   TVA-like synthetic footprint (CEII-free). A learned surrogate plus
   adaptive importance sampling ranks scenarios by expected unserved energy
   (EUE) and by N-k contingency sets.
4. *Demonstration (months 12-18), absorbing FA1.* How much large-load
   flexibility (firm, pause, shift) is needed to hold EUE at the
   weather-blind level in the engine's worst 1% of hours, compared with EPRI's
   headroom result (Johnson, Blanford and Bistline 2026)?

**Falsifiable hypotheses with measurable criteria** (to meet NOFO V.A.1):
- *H1, tail fidelity.* For ≥10 river-cooled plant sites and the regional load
  centroid, generated seasons reproduce (a) the upper-tail dependence
  coefficient of heat versus low-flow or warm-river pairs and (b) the
  spatial co-occurrence of derate-triggering days, within the 90% bootstrap
  confidence intervals of held-out observations and E3SM-RRM reference
  runs; 1-in-50-year joint return levels within ±15%. Falsified if either
  metric falls outside.
- *H2, search efficiency (the "new learning curve").* The engine recovers
  ≥90% of the top-1% EUE scenarios found by brute-force Monte Carlo
  (≥10^5 synthetic seasons) using ≤5% of the grid evaluations (≥20× fewer).
  Stretch target 100×. Falsified if recall stays below 80% at 10% of the
  evaluations.
- *H3, decision relevance.* Planning with engine-found scenarios changes
  outcomes compared with historical-weather-year planning: EUE in the worst
  1% hours is underestimated ≥2× by weather-blind planning, or the firm
  flexibility required of new large loads rises ≥25%. Falsified if both
  differences are <10%. (A null result is still useful to ARPA-E: it would
  show that weather-year planning is adequate.)

**Deliverables.** An open-source engine with a benchmark suite (synthetic
seasons, derate library, test-grid cases); validation report on H1-H3; a
"size of the prize" memo with candidate technical targets for a possible
ARPA-E program; two papers. TT&O ≥5%: utility and ISO briefings and the
ARPA-E Summit.

**Budget sketch (federal share ≤ $500K).** UT Knoxville about $330K (PI
summer months; two graduate students, Gao and Jin; compute; TT&O ≥$25K).
ORNL Field Work Proposal about $120K-$150K (river-temperature and E3SM-RRM
data support). Power-systems co-PI effort inside the UT budget. Whether
ORNL's funding counts toward the $500K federal cap should be confirmed with
the ARPA-E Grants Officer mailbox (the NOFO sets the cap on "the Federal
share of awards").

**Closest existing projects and papers, and the gap.**
- ASU's DOE Genesis Mission project screens "thousands of scenarios" with AI
  to find "the most critical scenarios" ([ASU](https://news.asu.edu/20260722-science-and-technology-asu-awarded-doe-genesis-mission-grant-electrical-grid-reliability)).
  It is the closest DOE-funded work. Gap: the public summary does not say
  that it generates physically consistent compound hydro-climate events, or
  that it links them to thermoelectric and hydro cooling-water derating and
  AI large loads. FA2 must state this distinction explicitly, and
  confirming it is the first question for the FASTER program mailbox.
- GE Vernova's DynaGridFM (ARPA-E Vision OPEN 2024, $3.43M) predicts
  operational violations with a grid foundation model ([ARPA-E](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/dynamic-grid-foundation-model-based-rapid-decision-support-fully-dynamic-grid)).
  It works on the grid-state side for operations; FA2 is on the
  hazard-generation side for planning. They are complementary, and FA2
  should cite it as a possible downstream user.
- Columbia's PERFORM risk dashboard uses "stress-testing statistical factor
  models" ([ARPA-E](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/risk-aware-power-system-control-dispatch-and-market-incentives));
  Georgia Tech's RAMC covers extreme weather in market clearing
  ([ARPA-E](https://arpa-e.energy.gov/programs-and-initiatives/search-all-projects/risk-aware-market-clearing-power-systems-ramc)).
  Both are operational (minutes to days) and statistical; neither generates
  compound hydro-climate tails.
- Johnson, Blanford and Bistline (2026) size large-load headroom without
  hydro-climate derating ([arXiv 2611.00462](https://arxiv.org/abs/2611.00462)).
  FA2's demonstration tests whether derating changes their conclusion.
- Generative hot-dry compound sampling ([EGU26-22138](https://meetingorganizer.copernicus.org/EGU26/EGU26-22138.html))
  and BNL extreme-scenario sampling ([BNL](https://www.bnl.gov/compsci/mathematics/ml/extreme-weather.php))
  generate hazards but are not, as far as found, linked to infrastructure
  derating with a measured search speedup. EPRI's own question, whether AI
  gets the joint statistics right, is exactly what H1 tests
  ([EPRI](https://restservice.epri.com/publicattachment/98532)).
- PNNL GridCoPilot analyzes historical thermal events with LLM queries
  ([PNNL](https://www.pnnl.gov/publications/gridcopilot-thermal-events-llm-based-platform-power-grid-reliability-analysis));
  it does not generate unseen events.
- Turner's ERCOT multi-reservoir drought model and the ORNL TVA AI Testbed
  cover drought and water-temperature effects on plants
  ([PNNL](https://www.pnnl.gov/publications/multi-reservoir-model-projecting-drought-impacts-thermoelectric-disruption-risk-across);
  [ORNL news](https://www.ornl.gov/news/sean-turner-using-ai-bridge-river-models-power-grid-operations)).
  These are hazard-to-asset inputs FA2 would build on, which is a reason to
  invite Turner.

**Novelty.** Planning-grade generative sampling of *compound* hydro-climate
tails, constrained by compound-event indicators and validated on tail
dependence, then linked to cooling-water and ampacity derating and to AI
large loads, with a pre-registered speedup target. The cost of finding the
events that matter becomes the performance metric. This is a capability
claim, not a hazard study.

**Why us (talent pool facts only).**
- PI first-authored "Evaluating the effects of heatwave events on
  hydrological processes in the contiguous United States (2003-2022)"
  (*J. Hydrol.* 2024) and the flash-drought water-use-efficiency and recovery
  paper (*AFM* 2026), and leads "Compound Indicators for Vulnerable
  Ecosystems (CIVE v1.0)" (under 2nd revision).
- PI co-authored "Wildfire-Power Grid Interactions: Feedback, Impacts,
  Monitoring, Modeling, and Mitigation Strategies" (*RSER* 232, 2026, with
  Jiafu Mao, Grant Buster, Xiaoying Shi, Mingzhou Jin, Fangxing Fran Li and
  Peter E. Thornton) and the Southeast fire review "Living with Fire in the
  Humid Southeastern US" (under review).
- PI co-authored the E3SMv3 regionally refined model overview (*JAMES*,
  under review) and is PI of the DOE/ORNL vulnerability grant ($229,835),
  giving an existing ORNL working relationship.
- PI holds the USGS 104b TDEC grant on data center and SMR withdrawals and
  thermal discharges and the ISSE grant on the local footprint of AI data
  centers, and has a submitted paper on electricity-related water
  consumption for projected data-center load growth.
- Yifan Gao's robust-siting paper under interconnection-queue uncertainty and
  interest in ML-assisted combinatorial optimization map onto the search
  layer. Shi Jin's tariff- and moratorium-aware Tennessee Valley siting model
  provides AI-campus load locations, and Shi Jin's diffusion-model workflow
  and server test-engineering experience support the ML pipeline.
- Co-PI on the FFAR remote-sensing decision-support tool for flash droughts
  and floods: experience turning hazard indices into a decision product.
- Gap in "why us": no power-systems or resource-adequacy record. A
  power-systems co-PI is needed to meet the 30% team criterion.

**Fundability against FASTER criteria.**
- *Impact (30%):* data center load growth and extreme weather are both in
  the director's stated rationale. The target is a ≥20× cut in compute
  needed for tail stress testing, which scales nationally. Transition path:
  an open engine that utilities, ISOs and the downstream tools (DynaGridFM,
  Genesis) can use.
- *Merit (30%):* three pre-registered hypotheses with numerical
  falsification criteria and a brute-force benchmark. Preliminary data:
  published heatwave, flash-drought and compound-indicator work plus the
  IS1 event catalog, if IS1 is funded (reuse as data only).
- *Team (30%):* the weakest criterion; adding the power co-PI and ORNL is
  essential.
- *Management (10%):* 18-month, four-task plan with go/no-go at month 8
  (H1).
- Policy factors: portfolio balance (Earth-system science plus industrial
  engineering is unusual in ARPA-E grid awards; Southeast region; an
  assistant professor lead); low likelihood of other funding for the
  combined capability (inference).

**Risks.**
- *Nonresponsiveness 1, "not distinct from other DOE offices":* DOE BER
  **B1** (E3SM-RRM water availability for energy expansion) and the ASU
  Genesis tool. Mitigation: FA2 uses existing E3SM-RRM output only, makes no
  Earth-system predictability claims, and states its distinction from the
  Genesis project. If B1 is submitted to BER, list it in Current and Pending
  Support with a scope statement.
- *Nonresponsiveness 2, "basic research" or "not an energy technology":*
  mitigated by the speedup metric, software deliverable and transition
  plan.
- *Overlap with tracked NSF ideas:* **EPCL P1** Thrust 1 builds
  "regime-conditioned, spatially correlated scenarios of ... plant derates".
  This is FA2's core. Rule: if FA2 goes to ARPA-E, P1 must treat scenarios
  as an input (cite FA2) and keep only its DRO hosting-capacity theory, or
  P1 waits until FA2 is decided. **NOAA CPO N1** (due 2027-02-09, one week
  after FASTER) must stay on interpretable thresholds and early warning from
  NOAA products, not generative tail sampling. **IS1/IS2** (ISSE seeds) can
  supply the event catalog and transmission cases as data, not aims.
  **CMMI C2** and **CAREER K1** must not carry the stress-test engine.
- *Overlap with funded grants:* the 104b TDEC grant owns facility
  withdrawal and thermal-discharge decision support. FA2 uses regulatory
  limits only as derate constraints and must say so.
- *Technical:* generative models may fail on tails (H1 is the go/no-go);
  CEII limits real TVA network data (use synthetic grids); compute
  (mitigated by the surrogate).
- *STRONG-DS (DE-FOA-0003643)* is unidentified. If it is a focused program in
  this space, FA2 becomes nonresponsive. Recheck eXCHANGE before
  submitting.

**Verdict: Pursue.** First step: send the 5-question pre-submission note to
the FASTER program mailbox in December. Secure a power-systems co-PI and an
ORNL Field Work Proposal before mid-January.

**Draft answers for optional pre-submission engagement (≤200 words each in the final).**
1. *Problem:* The grid is planned against a few historical weather years,
   while heat, drought, warm rivers and fire weather increasingly strike
   together and AI campuses add large new loads. The events most likely to
   cause blackouts are the ones planners never simulate.
2. *Why unsolved:* Brute-force simulation of compound weather tails is too
   expensive. Today's AI weather generators are not tested on joint tail
   statistics, and hazard models are not linked to cooling-water and ampacity
   derating of specific assets.
3. *What is new, why now:* A physics-constrained generative sampler,
   validated on tail dependence and steered by a grid-impact surrogate,
   linked to asset derate functions. Now: large-load growth, regionally
   refined Earth-system output, and mature generative models.
4. *Metrics:* H1 tail-dependence and co-occurrence within the 90% CI and
   1-in-50-year joint return levels ±15%; H2 ≥90% recall of the top-1% EUE
   scenarios at ≤5% of brute-force evaluations (stretch 100×); H3 ≥2× EUE
   underestimate or ≥25% change in required large-load firm flexibility
   versus weather-year planning.
5. *Deliverables:* open engine and benchmark suite; validation report;
   program-sizing memo with candidate technical targets; utility and ISO
   briefings.

#### FA1. Compute as a resilience resource: how much firm capacity can weather-aware AI-load flexibility replace during compound heat-drought derates? — Revise (fold into FA2 as Task 4)

**Team.** Same as FA2. An optional advisor with a load-flexibility record
(see collaborator notes).

**Question and approach.** Using EPRI-style hourly co-optimization on a
TVA-like synthetic system, compare the flexibility required of new AI
campuses under weather-blind headroom and under hazard-conditioned derates.
Value pause, shift and geo-migration envelopes in avoided EUE ($/kW-yr).
Target hypothesis: in the worst 1% of compound hours, regime-aware
flexibility contracts with the same annual curtailment cut EUE by ≥50%
compared with weather-blind contracts; falsified if <20%.

**Closest work and gap.** [Johnson, Blanford and Bistline 2026](https://arxiv.org/abs/2611.00462)
(weather-blind headroom; finds >90% curtailment needed in at least one hour
in most regions); [LBNL 2026](https://eta-publications.lbl.gov/sites/default/files/2026-07/integrading_ai_data_centers_with_the_power_grid.pdf)
(flexibility routes); the Duke "Rethinking Load Growth" report (not
verified here); EPRI DCFlex (registry). None conditions flexibility value on
hydro-climate derating. That gap is real, but it is the same gap EPCL **P1**
targets.

**Why us.** As FA2, plus Shi Jin's and Yifan Gao's Tennessee Valley siting
and queue models as sources of load location.

**Fundability and risks.** As a standalone it is close to "analysis
informing a program", but it overlaps P1 (hosting capacity and flexibility
envelopes) and IS2 (transmission reliability of AI loads), and the private
sector (EPRI DCFlex) works on it. A reviewer could call it "not distinct from
activities ... supported by ... the private sector".

**Verdict: Revise.** Keep it as FA2's demonstration task, which also
supplies FA2's hypothesis H3. Do not submit it separately.

#### FA3. SMR-data center campuses as resilience hubs, not fragile islands — Revise (hold)

**Team.** Yuefeng Hao (co-lead; hazard scenarios); a UT nuclear engineering
co-lead (registry candidate Jamie Coble) and a power-electronics or
microgrid co-lead (candidate Fred Wang, new; ARPA-E OPEN 2015 microgrid PI);
Yifan Gao (robust sizing); ORNL or INL partner; TVA as advisor. None
contacted.

**Question and approach.** During a regional compound-hazard outage, can a
co-located SMR + AI campus curtail compute within minutes and export enough
power to black-start or carry critical regional loads? What reactor
flexibility, on-site storage and protection envelope would that need?
Target hypothesis: a 300 MWe-class campus can restore ≥100 MW of critical
load within 4 hours in ≥80% of sampled outage scenarios without exceeding
reactor ramp limits; falsified if <50%.

**Closest work and gap.** DOE OE Microgrids R&D Strategic Plan Topic 7
(draft, March 2026) already covers "Advanced reactor flexibility and black
start" and data centers ([DOE](https://www.energy.gov/documents/microgrid-rd-strategic-plan-topic-7-small-nuclear-reactors-future-microgrids));
an INL islanded 250 MWe data center economics study (search snippet); ASCE
guidance on black-start harmonization (search snippet). The gap, quantified
regional resilience value under compound hazards, exists, but DOE OE's plan
makes the "distinct from other DOE offices" test risky.

**Why us.** USGS 104b TDEC grant (data centers + SMRs in Tennessee); Shi
Jin's Tennessee Valley siting model; PI hazard expertise. No nuclear or
power-systems record in the lab.

**Risks.** Overlaps ORAU Powe **PW1**, which must already exclude water and
thermal discharge; FA3 would need to exclude mineral supply too. Overlaps
the 104b scope if cooling water enters. Two co-leads must be recruited. In
addition, the NOFO's "advanced nuclear" area is mainly reactor technology.

**Verdict: Revise (hold).** Submit only as a second, scientifically distinct
FASTER application if a nuclear and a power co-lead commit by early
January. Otherwise keep it for a later FASTER round (FASTER is described as
"a continuing opportunity").

#### Which idea goes where (FASTER versus tracked calls)
- **FASTER hosts FA2** (with FA1 and FA10 as tasks and FA4 as the
  fire-weather module). One application. A second (FA3) only with new
  co-leads.
- **FA2 versus EPCL P1:** the scenario engine belongs to FA2. P1 keeps
  distributionally robust hosting capacity and flexibility-envelope theory
  and cites FA2's scenarios as input. If both are pending, list each in the
  other's Current and Pending Support.
- **FA2 versus NOAA N1 (2027-02-09):** N1 = interpretable thresholds and
  early warning; FA2 = generative tail sampling for planning. Do not reuse
  the same aims text.
- **FA2 versus DOE BER B1:** B1 = E3SM-RRM science of water availability;
  FA2 uses existing model output only. Both are DOE, so the scope statement
  matters (NOFO V.A.1, "any other office within DOE").
- **FA2 versus ISSE IS1/IS2:** the seeds can provide preliminary data and an
  event catalog; FASTER must add the generator, the search speedup and the
  validation.
- **FA3 versus PW1 and 104b:** no minerals, no water or thermal discharge.

#### Open items
- Recheck eXCHANGE for STRONG-DS (DE-FOA-0003643) and any new ARPA-E focused
  NOFO on grid resilience or data centers before writing.
- Ask the Grants Officer mailbox (by 2027-01-21) whether an FFRDC Field Work
  Proposal counts toward the $500K federal share.
- Confirm with UT Knoxville that a fixed-amount grant (the NOFO's expected
  mechanism when no cost share is required) suits the budget plan.
- The ISSE 2025-2026 annual report lists a DOE Office of Science project with
  Hao as co-PI that is not in the talent pool files (flagged in
  [2026-11-25.md](../../2026-11-25.md)). It must appear in Current, Pending
  and Past Support (DOE asks for 5 years of past support), and the user
  should add it to the resource files.

### Gaps
- The Duke "Rethinking Load Growth" PDF returned a bot-check page, and the
  ORNL staff and news pages returned 403. Their content comes from search
  snippets only.
- The ASU Genesis project's technical scope beyond the news release is
  unknown, so the FA2 distinction rests on the public summary.
- No ARPA-E statement says whether analysis-only or software proposals will
  be competitive in FASTER. Past evidence (IDEAS) shows they are a small
  minority.
- Whether IGNIITE 2026 (early-career, $500K) is still open, and whether the
  PI (Ph.D. 2022) qualifies, was not checked. It could be an alternative
  venue for FA2 or FA3.
- No incumbent industry figure for how many weather years planning studies
  use was verified. The "few historical weather years" framing is an
  inference and needs a citation in the proposal.
