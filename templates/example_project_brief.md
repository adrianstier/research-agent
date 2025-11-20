# Research Project Brief - Example

## 1. Project Title
Impact of Restoration Activities on Coral Reef Resilience in the Caribbean

## 2. Umbrella Question
How do different coral restoration techniques affect reef ecosystem resilience to climate stressors?

## 3. Nested Questions & Hypotheses

### Q1: Does restoration technique (nursery-based vs direct transplantation) affect coral survival and growth?
- **H1a:** Nursery-based corals will show higher initial survival rates due to pre-adaptation
  - Mechanism: Controlled nursery conditions allow stress hardening
  - Prediction: >15% survival difference in first 6 months
- **H1b:** Direct transplantation will show faster growth rates in surviving colonies
  - Mechanism: Reduced handling stress and earlier establishment
  - Prediction: 20% greater linear extension after 12 months

### Q2: Do restored reefs show greater resilience to thermal stress events?
- **H2a:** Restored reefs with higher coral cover will maintain function during bleaching
  - Mechanism: Greater redundancy and functional diversity
  - Prediction: <30% decline in primary productivity during thermal stress
- **H2b:** Nursery-based restoration will produce more stress-tolerant colonies
  - Mechanism: Selection and conditioning in nursery environment
  - Prediction: 40% lower bleaching severity compared to direct transplants

### Q3: What is the effect of restoration on associated fish and invertebrate communities?
- **H3a:** Restored sites will show increased fish abundance within 2 years
  - Mechanism: Increased habitat complexity and food availability
  - Prediction: 2x fish biomass compared to degraded control sites
- **H3b:** Community composition will shift toward reef-associated specialists
  - Mechanism: Habitat filtering as reef structure develops
  - Prediction: 30% increase in herbivorous fish proportion

## 4. System & Concepts

- **Focal system:** Caribbean coral reefs, shallow reef terrace (5-15m depth)
- **Key taxa / entities:**
  - Scleractinian corals (focus: *Acropora cervicornis*, *A. palmata*, *Orbicella faveolata*)
  - Reef fish assemblages (herbivores, piscivores, invertivores)
  - Macroalgae communities
  - Coral-associated invertebrates (gastropods, urchins, crustaceans)
- **Scales (space, time):**
  - Spatial: 12 reef sites (4 restored nursery-based, 4 restored direct, 4 degraded controls)
  - Each site: 50m x 50m monitoring area
  - Temporal: 3-year monitoring period (2021-2024)
  - Monthly surveys for 18 months, then quarterly
- **Core mechanisms of interest:**
  - Coral survival, growth, and reproduction
  - Reef structural complexity effects on community assembly
  - Stress tolerance and resilience to thermal anomalies
  - Trophic interactions and ecosystem functioning

## 5. Data Overview

### Primary Data Sources
- **Data source(s):**
  1. Field monitoring data (2021-2024):
     - Photoquadrat surveys (coral cover, composition)
     - Fish visual census (belt transects)
     - Coral colony measurements (size, health, growth)
     - Water quality (temperature, light, nutrients)
  2. Restoration activity records:
     - Coral sourcing and nursery operations
     - Transplantation dates, methods, locations
     - Maintenance and intervention logs
  3. Environmental monitoring:
     - Satellite sea surface temperature (NOAA Coral Reef Watch)
     - DHW (Degree Heating Weeks) during study period
     - Local weather station data

### Data Structure
- **Observational vs experimental:** Quasi-experimental (restoration sites selected, not randomized)
- **Response variables:**
  - Coral: percent cover, colony density, size distribution, bleaching prevalence
  - Fish: species richness, abundance, biomass, trophic composition
  - Function: calcification rates, herbivory rates
- **Predictor variables:**
  - Restoration treatment (3 levels: nursery, direct, control)
  - Time since restoration (months)
  - Site characteristics (depth, exposure, distance to source populations)
  - Environmental conditions (temperature anomalies, DHW)
- **Random effects / grouping:**
  - Site (nested within treatment)
  - Survey date
  - Observer (for fish surveys)
- **Known limitations / quirks:**
  - Unbalanced temporal sampling (monthly → quarterly shift)
  - Two control sites lost to hurricane damage in 2023 (incomplete data)
  - Temperature logger failures at 3 sites (6-month gaps)
  - COVID-19 interruption (3-month gap in 2021)

## 6. Target Outlet & Constraints

- **Target journals:**
  - Primary: *Ecological Applications* or *Conservation Biology*
  - Alternative: *Coral Reefs*, *Marine Ecology Progress Series*
- **Word limits:**
  - ~7,000 words main text for *Ecological Applications*
  - Abstract: 350 words max
- **Figure/table limits:**
  - 6-8 main figures
  - Unlimited supplementary materials
- **Any style constraints:**
  - Effect sizes and confidence intervals required
  - Open data and reproducible code expected
  - Conservation implications must be explicit

## 7. Deliverables

### Primary Deliverables
- **Main manuscript:**
  - Introduction (lit review + framework)
  - Methods (detailed, reproducible)
  - Results (organized by questions)
  - Discussion (synthesis + management implications)

- **Core figures (F1–F6):**
  - F1: Conceptual framework diagram
  - F2: Coral survival and growth over time by treatment
  - F3: Coral cover and composition by treatment
  - F4: Fish community structure (ordination + key metrics)
  - F5: Bleaching response during 2023 thermal stress event
  - F6: Summary of restoration outcomes across metrics

- **Supplementary information:**
  - S1: Site maps and characteristics
  - S2: Full model specifications and diagnostics
  - S3: Complete species lists
  - S4-S10: Additional time series and analyses

### Supporting Deliverables
- **Reproducible code repo:**
  - R scripts for all analyses
  - Data cleaning and QA pipeline
  - Figure generation code
  - README with instructions

- **Data & code availability statements:**
  - Data: Dryad or Figshare
  - Code: GitHub public repository
  - DOIs for both

- **Preregistration / transparency:**
  - Analysis plan registered on OSF (if required by journal)

## 8. Known Risks & Confounders

### Potential Biases
1. **Site selection bias:**
   - Issue: Restored sites may have been selected for favorable conditions
   - Mitigation: Control for site characteristics (depth, wave exposure) in models
   - Sensitivity: Compare restored sites to historical baselines

2. **Observer bias in fish surveys:**
   - Issue: 3 different observers over study period
   - Mitigation: Include observer as random effect; cross-calibration analysis
   - Limitation: Cannot fully separate observer from time effects

3. **Survivorship bias:**
   - Issue: Only successful restoration sites may remain in dataset
   - Mitigation: Document and analyze failed sites separately
   - Report: Include all attempts, not just successful ones

### Confounders
1. **Hurricane impacts (2023):**
   - Affected: 8 of 12 sites (some damage)
   - Confounds: Time-since-restoration and treatment effects
   - Approach: Include hurricane as time-varying covariate; before/after analysis

2. **Pre-existing site differences:**
   - Issue: Sites differ in baseline coral cover, fish assemblages
   - Mitigation: Include baseline covariates; use change-from-baseline as response
   - Alternative: Match sites post-hoc using propensity scores

3. **Regional temperature patterns:**
   - Issue: Spatially autocorrelated thermal stress
   - Mitigation: Include spatial correlation structure in models
   - Check: Compare within-region treatment effects

### Missing Data
1. **Temperature logger failures:**
   - Variables: In-situ temperature at 3 sites (6-month gaps)
   - Mechanism: Likely MCAR (equipment failure)
   - Handling: Use satellite SST as proxy; impute with regional data

2. **Control site loss:**
   - Variables: Complete loss of 2 control sites post-hurricane
   - Mechanism: MAR (related to exposure)
   - Handling: Complete case analysis; sensitivity analysis with imputation

3. **COVID interruption:**
   - Variables: 3-month gap in all monitoring (2021)
   - Mechanism: MCAR
   - Handling: No interpolation; model as discrete time points

### Design Limitations
1. **Lack of randomization:**
   - Impact: Cannot make strong causal claims
   - Approach: Use causal inference methods (DAGs, sensitivity analyses)
   - Language: Frame results as "associated with" not "caused by"

2. **Limited replication:**
   - Impact: Only 4 sites per treatment level
   - Approach: Multi-level models to account for site-level variation
   - Limitation: Acknowledge limited generalizability

3. **Short time series:**
   - Impact: 3 years may not capture long-term outcomes
   - Approach: Compare to literature on recovery timescales
   - Future: Recommend continued monitoring

### Assumptions to Verify in EDA
- Assumption 1: Coral growth is approximately linear over the study period
- Assumption 2: Fish survey detectability is consistent across sites and times
- Assumption 3: Control sites represent counterfactual (no restoration) condition
- Assumption 4: Bleaching response is comparable to responses in other thermal events

---

## Notes for Research PRD Agent
- Key tension: quasi-experimental design limits causal inference
- Critical to separate direct effects from site selection effects
- Need robust sensitivity analyses given missing data
- Conservation relevance must be explicit for target journals
- Consider dose-response: total coral transplanted vs outcomes

## Notes for Data QA Agent
- Priority: Validate coral size measurements (outliers common)
- Check: GPS coordinates and site assignments
- Flag: Survey dates with fewer than expected quadrats
- Investigate: Apparent spike in fish abundance (Jul 2023) - real or artifact?

## Notes for Modeling Agent
- Key challenge: Repeated measures + site clustering + temporal autocorrelation
- Consider: GLMM with site random effects + AR(1) temporal structure
- Effect sizes: Focus on percent change in coral cover, fish biomass
- Plan for: Multiple comparisons (3 questions x multiple responses)
