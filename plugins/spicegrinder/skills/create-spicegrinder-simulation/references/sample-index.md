# Sample index

Generated from the samples by `SampleIndex --write`; do not edit. One line per sample model: its file, its tier, the first line of its header comment, and the components it uses. To start a model, find the samples nearest your task here (by domain words in the description, or by the components), and read only those.

| Sample | Tier | What it shows | Components |
|---|---|---|---|
| samples/compact-prototype/clinical-trial-multi-site.sgm | Pro | Prototype .sgm translation of samples/pro/health/clinical-trial-multi-site.xml. | Import, Mix |
| samples/compact-prototype/dnd-ability-scores.sgm | Free | Prototype .sgm translation of samples/dnd-ability-scores.xml -- see | Arrange, Calculate, Redimension, ToInteger, Uniform |
| samples/compact-prototype/import-demo.sgm | Pro | Prototype .sgm translation of samples/pro/import-demo.xml. Deliberately keeps the | Constant, Import, Mix |
| samples/compact-prototype/patient-vitals.sgm | Free | Prototype .sgm translation of samples/health/patient-vitals.xml. | MultivariateNormal |
| samples/compact-prototype/site-arm-lib.sgm | Free | Prototype .sgm translation of samples/pro/health/site-arm-lib.xml. Loadable standalone | Binomial, Mix |
| samples/dnd-ability-scores.xml | Free | BONUS (Free): old-school D&D ability scores — 3d6, six times, no rerolls. | Arrange, Calculate, Redimension, ToInteger, Uniform |
| samples/financial/card-amounts-by-hour.xml | Free | Card payments whose amount and risk score drift with the hour of day (TODO-128 C1) | Calculate, ConditionalNormal, Uniform |
| samples/financial/card-amounts-quantile-copula.xml | Free | Card payments with a realistic amount distribution and a count that moves with it (TODO-128 C3) | Copula, Poisson, QuantileTable |
| samples/financial/claims-frequency-severity.xml | Free | SHOWCASE (Free): Insurance claim frequency & severity | Append, Lognormal, Poisson |
| samples/financial/stock-return-step.xml | Free | EXAMPLE (Free): Single-period stock return factor | Normal |
| samples/health/claims-from-synthea-free.xml | Free | FREE-TIER variant of samples/pro/health/claims-from-synthea.xml. | Append, Lognormal, Poisson, ToInteger, Uniform |
| samples/health/clinical-trial-arms.xml | Free | SHOWCASE (Free): Clinical trial binary outcomes (control vs treatment) | Binomial, Mix |
| samples/health/patient-vitals.xml | Free | EXAMPLE (Free): Patient vital signs (HR, SBP, SpO2) via Multivariate Normal | MultivariateNormal |
| samples/org-bundle-example/libraries/org-constant.xml | Free | — | Constant |
| samples/pro/address-ca.xml | Pro | Sample SpiceGrinder model: Canadian street addresses, formatted the way Canada Post writes them. | Address, FlatFile |
| samples/pro/address-columns.xml | Pro | Sample SpiceGrinder model: a street address split into separate columns with Extract. | Address, Extract, FlatFile |
| samples/pro/address.xml | Pro | Sample SpiceGrinder model: nominal-realism US street address via the Address generator. | Address, FlatFile |
| samples/pro/appointment-time.xml | Pro | Sample SpiceGrinder model: business-hours appointment time via the Time generator. | Time, Uniform |
| samples/pro/benchmarks/anomaly-latency.xml | Pro | Anomaly detection benchmark with known truth (USE-5, D75): a web service's metrics per minute, with every incident labeled. | Append, Calculate, Normal, Recur, Sequence, ToInteger, Uniform |
| samples/pro/benchmarks/causal-uplift.xml | Pro | Causal inference benchmark with known truth (USE-5, D75): an offer sent to some customers, with both potential outcomes kept. | Append, Calculate, Exponential, Lognormal, Normal, Sequence, ToInteger, Uniform |
| samples/pro/benchmarks/forecast-demand.xml | Pro | Forecasting benchmark with known truth (USE-5, D75): two years of hourly orders at a store, and the mean they were drawn from. | Append, Calculate, Draw, Sequence, ToInteger |
| samples/pro/benchmarks/fraud-payments.xml | Pro | Fraud detection benchmark with known truth (USE-5, D75): card payments, a few of them fraud, each labeled with its pattern. | Append, Calculate, Normal, Sequence, ToInteger, Uniform |
| samples/pro/business-day.xml | Pro | Sample SpiceGrinder model: US federal business day via the BusinessDay generator. | BusinessDay, Constant |
| samples/pro/chinook-employee-details.xml | Pro | Pro/Import library for database-chinook.xml: an employee's own columns. | Address, Append, Arrange, Calculate, Constant, Email, Extract, FlatFile, Import, Lookup, Uniform |
| samples/pro/chinook-person.xml | Pro | Pro/Import library for database-chinook.xml: a person's name from the US frequency lists. | Append, Constant, FlatFile, Mix, PersonAssembler |
| samples/pro/chinook-title.xml | Pro | Pro/Import library for database-chinook.xml: a title of one to three common words. | Append, Constant, FlatFile, Mix, PersonAssembler |
| samples/pro/collaborate-demo.xml | Pro | Sample SpiceGrinder model: the Collaborate channel worked example. | CollaborationBeacon, CollaborationWatcher, Constant |
| samples/pro/company-name.xml | Pro | Sample SpiceGrinder model: business/company name via the CompanyName generator. | Append, CompanyName, FlatFile |
| samples/pro/const-lib.xml | Pro | — | Constant |
| samples/pro/copula-mixture-payments.xml | Pro | Card payments as a mixture of regimes (TODO-128 C2, D53) | CopulaMixture |
| samples/pro/creditcard.xml | Pro | Sample SpiceGrinder model: credit card number via the CreditCard generator (default mode). | CreditCard, FlatFile |
| samples/pro/d6-lib.xml | Pro | Pro/Import library: a single reusable "d6" unit: Uniform[1,7) -> ToInteger(floor). | ToInteger, Uniform |
| samples/pro/database-chinook.xml | Pro | A music store database in one file (Chinook): eleven tables, artists to invoice lines, every key and reference kept. | Address, Append, Arrange, Calculate, Categorical, Constant, Distinct, Email, Empirical, Exponential, Extract, FlatFile, Import, Lognormal, Lookup, Mix, Pool, QuantileTable, Recur, Rows, Sequence, Switch, ToInteger, Uniform |
| samples/pro/database-clinic-rules.xml | Pro | The clinic test data with the app's two rules built in: database-clinic.xml after the walkthrough's step 4 fix. | Append, Arrange, Calculate, Categorical, Constant, Distinct, Empirical, Poisson, Pool, Recur, Rows, Sequence, ToInteger, Uniform |
| samples/pro/database-clinic.xml | Pro | Test data for a clinic scheduling app, from its schema alone (database-clinic-schema.sql, PostgreSQL) and what the | Append, Arrange, Calculate, Categorical, Constant, Empirical, Poisson, Pool, Recur, Rows, Sequence, ToInteger, Uniform |
| samples/pro/database-mailings.xml | Pro | A table library (D70): this database takes its customers from the shop database beside it, so the shop's | Append, Categorical, Constant, Rows |
| samples/pro/database-returns.xml | Pro | A table group (D71): this database takes the shop's order lines with every table they need, in one step, and adds | Append, Bernoulli, Categorical, Constant, Pool, Rows |
| samples/pro/database-shop.xml | Pro | A shop database in one file: customers, products, orders and order lines, with every key and reference kept. | Append, Arrange, Bernoulli, Calculate, Categorical, Constant, Distinct, Draw, Empirical, Lognormal, Pool, QuantileTable, Recur, Rows, Switch, ToInteger, Uniform |
| samples/pro/date-of-birth.xml | Pro | Sample SpiceGrinder model: realistic adult date of birth via the Date generator. | Date, Uniform |
| samples/pro/declare-lib.xml | Pro | — | Constant |
| samples/pro/demographics-ma.xml | Pro | People drawn from the real populations of Massachusetts's 351 towns and cities (Pro; TODO-113) | Demographics, FlatFile |
| samples/pro/dnd-ability-scores-import.xml | Pro | Pro companion to samples/dnd-ability-scores.xml (Free): same "3d6, six times, no rerolls" | Arrange, Calculate, Import, Redimension |
| samples/pro/dnd-ability-scores-roll-die.xml | Pro | Pro: the D&D ability scores (3d6, six times, no rerolls) one layer further up. | Arrange, Calculate, Import, Redimension |
| samples/pro/domain-name.xml | Pro | Sample SpiceGrinder model: domain/website name via the DomainName generator. | Append, DomainName, FlatFile |
| samples/pro/draw-population.xml | Pro | Survivors and births among a population that is state: a Binomial whose size and probability come from the model (Pro). | Append, Calculate, Draw, SharedState, StateRead, StateWrite |
| samples/pro/ein.xml | Pro | Sample SpiceGrinder model: US Employer Identification Number via the EIN generator. | EIN |
| samples/pro/email-random.xml | Pro | Sample SpiceGrinder model: random-word email address via the Email generator | Email, FlatFile |
| samples/pro/email.xml | Pro | Sample SpiceGrinder model: name-based email address via the Email generator (default mode). | Append, Constant, Email, FlatFile, Mix, PersonAssembler |
| samples/pro/extinction-paths.xml | Pro | A probability from many paths: how often does a fluctuating population die out within 50 years? (Pro, for the declares) | Normal, Recur |
| samples/pro/financial/ach-file.xml | Pro | SHOWCASE (Pro): a complete, blocked NACHA ACH file. | Constant, Lognormal, NachaEntryRender, NachaFileAssembler, RoutingNumber |
| samples/pro/financial/claims-core-lib.xml | Pro | PRO LIBRARY: Frequency + Severity as a reusable Append root. | Append, Lognormal, Poisson |
| samples/pro/financial/claims-imported.xml | Pro | PRO: Claims observation via Import of claims-core-lib.xml (decomposition demo). | Import |
| samples/pro/financial/claims-severity-perturbed.xml | Pro | PRO SHOWCASE extension of Free claims-frequency-severity: | Append, Constant, Lognormal, Perturb, Poisson |
| samples/pro/growth-chart.xml | Pro | Infant weights drawn from the CDC growth charts (Pro; TODO-115) | Append, Bernoulli, GrowthChart, Uniform |
| samples/pro/health/claims-from-synthea.xml | Pro | Claims generated against a Synthea-derived member pool. | Append, FlatFile, Lognormal, Poisson |
| samples/pro/health/clinical-trial-multi-site.xml | Pro | PRO SHOWCASE: Multi-center clinical trial, pooled outcomes across 4 real-shaped sites — the | Import, Mix |
| samples/pro/health/fhir-claim-bundle.xml | Pro | A FHIR R4 Bundle for a prescription and its insurance claim (Pro; TODO-122): a patient, the Encounter, the MedicationRequest, | Append, Constant, Date, FhirBundleAssembler, FhirClaimRender, FhirEncounterRender, FhirExplanationOfBenefitRender, FhirIdRegistry, FhirMedicationRequestRender, FhirPatientRender, FlatFile, Mix, PersonAssembler, Uniform |
| samples/pro/health/fhir-condition-bundle.xml | Pro | A FHIR R4 Bundle with ICD-10-CM diagnoses (Pro; TODO-116): a patient, an Encounter, and two Condition resources: type 2 diabetes | Append, Constant, Date, FhirBundleAssembler, FhirConditionRender, FhirEncounterRender, FhirIdRegistry, FhirPatientRender, FlatFile, Mix, PersonAssembler, Uniform |
| samples/pro/health/fhir-encounter-bundle.xml | Pro | A FHIR R4 Bundle for one clinic visit (Pro; TODO-117): a patient, the Encounter, and the vital signs taken at it, each | Append, Constant, Date, FhirBloodPressureRender, FhirBundleAssembler, FhirEncounterRender, FhirIdRegistry, FhirObservationRender, FhirPatientRender, FlatFile, Mix, Normal, PersonAssembler, Uniform |
| samples/pro/health/fhir-immunization-bundle.xml | Pro | A FHIR R4 Bundle for one infant's vaccination visit (Pro; TODO-118): a patient, the Encounter, and two Immunization resources | Append, Constant, FhirBundleAssembler, FhirEncounterRender, FhirIdRegistry, FhirImmunizationRender, FhirPatientRender, FlatFile, Mix, PersonAssembler, Uniform |
| samples/pro/health/fhir-immunization-schedule.xml | Pro | AN ILLUSTRATIVE childhood immunization record, birth to 18 months (Pro; TODO-132): one FHIR R4 Bundle per child, with the child, | Append, Constant, FhirBundleAssembler, FhirEncounterRender, FhirIdRegistry, FhirImmunizationRender, FhirPatientRender, FlatFile, Mix, PersonAssembler |
| samples/pro/health/fhir-medication-bundle.xml | Pro | A FHIR R4 Bundle for one clinic visit with two prescriptions (Pro; TODO-119): a patient, the Encounter, and two MedicationRequest | Append, Constant, Date, FhirBundleAssembler, FhirEncounterRender, FhirIdRegistry, FhirMedicationRequestRender, FhirPatientRender, FlatFile, Mix, PersonAssembler, Uniform |
| samples/pro/health/fhir-procedure-bundle.xml | Pro | A FHIR R4 Bundle with ICD-10-PCS procedures (Pro; TODO-121): a patient, an Encounter, and two Procedure resources: a laparoscopic | Append, Constant, Date, FhirBundleAssembler, FhirEncounterRender, FhirIdRegistry, FhirPatientRender, FhirProcedureRender, FlatFile, Mix, PersonAssembler, Uniform |
| samples/pro/health/fhir-vitals-bundle.xml | Pro | SHOWCASE (Pro): a FHIR R4 Bundle carrying one patient and their vital-sign | Append, Constant, Date, FhirBloodPressureRender, FhirBundleAssembler, FhirIdRegistry, FhirObservationRender, FhirPatientRender, FlatFile, Mix, Normal, PersonAssembler, Uniform |
| samples/pro/health/patient-vitals-imported.xml | Pro | PRO: Same Perturb story as patient-vitals-perturbed.xml, but nominal physiology | Constant, Import, MultivariateNormal, Perturb |
| samples/pro/health/patient-vitals-perturbed.xml | Pro | — | Constant, MultivariateNormal, Perturb |
| samples/pro/health/site-arm-lib.xml | Pro | PRO LIBRARY: One clinical trial site's control-vs-treatment enrollment + outcome model — | Binomial, Mix |
| samples/pro/health/vitals-nominal-lib.xml | Pro | PRO LIBRARY: Nominal patient vitals (HR, SBP, SpO2) — Multivariate Normal. | MultivariateNormal |
| samples/pro/iban.xml | Pro | Sample SpiceGrinder model: International Bank Account Number via the IBAN generator. | FlatFile, IBAN |
| samples/pro/imei.xml | Pro | Sample SpiceGrinder model: 15-digit mobile device IMEI via the IMEI generator. | IMEI |
| samples/pro/import-demo.xml | Pro | — | Constant, Import, Mix |
| samples/pro/inventory-policy.xml | Pro | Simulation 101, lesson 5.5: the two-store, one-warehouse system with a policy to choose and a cost per day (PRO: SharedState, declare + Import). | Append, Arrange, Calculate, Copula, Import, NegativeBinomial, SharedState, StateRead, StateWrite |
| samples/pro/inventory-price-feedback.xml | Pro | Simulation 101, lesson 5.4: a price that reacts (PRO: SharedState). | Append, Calculate, NegativeBinomial, SharedState, StateRead, StateWrite, Switch |
| samples/pro/inventory-price-service.xml | Pro | Simulation 101, lesson 5.4 (optional section): the same price rule, computed by an outside service through ServiceCall (PRO: SharedState, ServiceCall). | Append, Calculate, NegativeBinomial, ServiceCall, SharedState, StateRead, StateWrite, Switch |
| samples/pro/inventory-shared-cellwise.xml | Pro | Simulation 101, lesson 5.2: the cell-for-cell translation of the 5.1 store, and why it is a different store (PRO). | Append, Calculate, NegativeBinomial, SharedState, StateRead, StateWrite |
| samples/pro/inventory-shared-rules.xml | Pro | Simulation 101, lesson 5.2: the row rule and the write rules of SharedState, with nothing random in the way (PRO). | Append, Calculate, Constant, Sequence, SharedState, StateRead, StateWrite |
| samples/pro/inventory-shared-store.xml | Pro | Simulation 101, lesson 5.2: the lesson 5.1 store rebuilt with SharedState (PRO). | Append, Calculate, NegativeBinomial, SharedState, StateRead, StateWrite |
| samples/pro/inventory-store-lib.xml | Pro | Simulation 101, lesson 5.3: a store as a library (PRO: SharedState, declare + Import). | Append, Arrange, Calculate, Constant, SharedState, StateRead, StateWrite |
| samples/pro/inventory-warehouse-split.xml | Pro | Simulation 101, lesson 5.3: two stores, two half-sized warehouses (PRO: SharedState, declare + Import). | Append, Arrange, Calculate, Copula, Import, NegativeBinomial, SharedState, StateRead, StateWrite |
| samples/pro/inventory-warehouse.xml | Pro | Simulation 101, lesson 5.3: two stores, one warehouse (PRO: SharedState, declare + Import). | Append, Arrange, Calculate, Copula, Import, NegativeBinomial, SharedState, StateRead, StateWrite |
| samples/pro/ipaddress.xml | Pro | Sample SpiceGrinder model: IPv4 address via the IPAddress generator (default mode). | IPAddress |
| samples/pro/ipv6address.xml | Pro | Sample SpiceGrinder model: IPv6 address via the IPv6Address generator. | IPv6Address |
| samples/pro/isbn.xml | Pro | Sample SpiceGrinder model: 13-digit ISBN via the ISBN generator. | FlatFile, ISBN |
| samples/pro/latency-baseline.xml | Pro | Simulation 101, lesson 4.1 (PRO). One request's latency (ms) from the shared library latency-lib.xml with its defaults: | Import |
| samples/pro/latency-crn-baseline.xml | Pro | Simulation 101, lesson 4.3, fair comparisons (PRO: Import). The CURRENT service: median 30 ms (the library default), sigma 0.8. | Import |
| samples/pro/latency-crn-newdeploy.xml | Pro | Simulation 101, lesson 4.3, fair comparisons (PRO: Import). The CANDIDATE deploy: median 33 ms, sigma 0.87 (exact p99 249.74 ms). | Import |
| samples/pro/latency-incidents-additive.xml | Pro | Simulation 101, lesson 4.4, incidents that ADD delay (PRO: Perturb with mode="add").  One row = one request. | Append, Constant, Exponential, Geometric, Lognormal, Perturb, ToInteger |
| samples/pro/latency-incidents.xml | Pro | Simulation 101, lesson 4.4, incidents (PRO: Perturb).  One row = one request. | Append, Constant, Exponential, Geometric, Lognormal, Perturb, ToInteger |
| samples/pro/latency-lib.xml | Pro | Simulation 101, lesson 4.1, a reusable baseline (PRO: declare + Import). The latency of one web request, in milliseconds, as a library. | Append, Arrange, Calculate, Constant, Lognormal |
| samples/pro/latency-override.xml | Pro | Simulation 101, lesson 4.1 (PRO). The same library, imported with two declared values overridden: median 33 ms, sigma 0.87. | Import |
| samples/pro/latency-replay.xml | Pro | Simulation 101, lesson 4.5, replaying history (PRO: FlatFile, declare + Import).  "Would that day's traffic have breached the SLO under the new deploy?" | Append, Import |
| samples/pro/latency-scenarios.xml | Pro | Simulation 101, lesson 4.2, scenarios (PRO: Import). Two scenarios of one service, both from the library latency-lib.xml, side by side; | Append, Import |
| samples/pro/latency-slo-lib.xml | Pro | Simulation 101, lesson 4.5, a traffic-replay library (PRO: FlatFile, declare + Import).  ONE ROW = ONE MINUTE. | Append, Arrange, Calculate, Constant, FlatFile |
| samples/pro/life-table.xml | Pro | Age at death for babies born in 2026, drawn from the Social Security Administration's period life table (Pro; TODO-114) | Append, Bernoulli, Constant, LifeTable |
| samples/pro/macaddress.xml | Pro | Sample SpiceGrinder model: 6-byte MAC address via the MACAddress generator. | FlatFile, MACAddress |
| samples/pro/npi.xml | Pro | Sample SpiceGrinder model: US National Provider Identifier via the NPI generator. | NPI |
| samples/pro/otel-shop.xml | Pro | A small web shop for observability test data (USE-1, D74). PRO: ProcessFlow. Time is in SECONDS; one row per event. | Categorical, Constant, Exponential, Lognormal, ProcessFlow |
| samples/pro/person-model.xml | Pro | Sample SpiceGrinder model: random US-style person identity. | Append, Constant, FlatFile, Mix, PersonAssembler |
| samples/pro/person-name-usa-female.xml | Pro | Sample SpiceGrinder model: realistically-frequency-weighted US female full name. | Append, FlatFile |
| samples/pro/person-name-usa-male.xml | Pro | Sample SpiceGrinder model: realistically-frequency-weighted US male full name. | Append, FlatFile |
| samples/pro/perturb-additive.xml | Pro | Perturb with mode="add": noise bursts that ride on a live baseline (PRO).  One row = one reading of a temperature sensor. | Exponential, Geometric, Normal, Perturb, ToInteger |
| samples/pro/phone.xml | Pro | Sample SpiceGrinder model: US (NANP) phone number via the Phone generator. | FlatFile, Phone |
| samples/pro/process-flow-atm.xml | Pro | An ATM with cash that runs out and a machine that can fail in the middle of a transaction (Pro). | Calculate, Exponential, ProcessFlow, Uniform |
| samples/pro/process-flow-blocking.xml | Pro | Blocking: a cutter that stops when the buffer in front of the welder is full (Pro; every number is a placeholder) | Constant, Exponential, ProcessFlow |
| samples/pro/process-flow-callcentre.xml | Pro | A call center: staff by shift, callers who hang up, and a line that fills (Pro). | Exponential, ProcessFlow |
| samples/pro/process-flow-checkout-day.xml | Pro | One day of the grocery store, ending when the last customer has left (PRO: ProcessFlow, closes). | Calculate, Exponential, Gamma, Lognormal, ProcessFlow |
| samples/pro/process-flow-checkout.xml | Pro | A grocery store's day as one ProcessFlow: shopping, then the checkout lane with the fewest customers (PRO: ProcessFlow). | Calculate, Exponential, Gamma, Lognormal, ProcessFlow |
| samples/pro/process-flow-claims-office.xml | Pro | A claims office open on weekdays from 09:00 to 17:00, closed on holidays (Pro; every number is a placeholder) | Exponential, FlatFile, Gamma, ProcessFlow |
| samples/pro/process-flow-clinic.xml | Pro | ProcessFlow, a network: a walk-in clinic with three stations and routing (PRO: ProcessFlow). | Exponential, ProcessFlow |
| samples/pro/process-flow-common-lines.xml | Pro | Three lines on one trunk: riders take whichever train comes first (Pro; every number is a placeholder) | Calculate, Categorical, Constant, Exponential, ProcessFlow |
| samples/pro/process-flow-day.xml | Pro | ProcessFlow with arrivals that follow the clock: a service desk over a day with a morning and an evening peak (PRO: ProcessFlow). | Exponential, ProcessFlow |
| samples/pro/process-flow-ed-resources.xml | Pro | An emergency department where the room and the physician are different resources (Pro). | Exponential, ProcessFlow |
| samples/pro/process-flow-elevators.xml | Pro | An office building's elevators: cars that carry people between floors (Pro). | Constant, Exponential, ProcessFlow |
| samples/pro/process-flow-grocery-store.xml | Pro | The Ep 02 grocery store, grown up: cashier shifts and a bank of self-checkout kiosks watched by one attendant (PRO: ProcessFlow, declare). | Append, Calculate, Exponential, Gamma, NegativeBinomial, ProcessFlow, Uniform |
| samples/pro/process-flow-households.xml | Pro | Households: a child's checkup waits while anyone in the household is sick (Pro; every number is a placeholder) | Calculate, Constant, Gamma, ProcessFlow, Sequence |
| samples/pro/process-flow-lifts-day.xml | Pro | Two lifts through a working day: up-traffic in the morning, down-traffic in the evening (Pro). | Bernoulli, Calculate, Constant, Exponential, ProcessFlow |
| samples/pro/process-flow-machine-repair.xml | Pro | Machine repair, a closed network (GAP-4, D76). PRO: ProcessFlow. Time is in HOURS; one row per event. | Exponential, ProcessFlow |
| samples/pro/process-flow-marketplace.xml | Pro | A marketplace fulfillment desk: orders are picked, packed by their own seller, and sent to review when packing runs long (Pro; every number is a placeholder) | Append, Categorical, Exponential, Gamma, ProcessFlow |
| samples/pro/process-flow-mmc.xml | Pro | ProcessFlow, the smallest case: a service desk with two agents and one line (M/M/2) (PRO: ProcessFlow). | Exponential, ProcessFlow, Recur |
| samples/pro/process-flow-mortality.xml | Pro | Lifetimes under an age-banded mortality hazard by sex (Pro; the rates are illustrative placeholders, not a published life table) | Categorical, Constant, Exponential, ProcessFlow |
| samples/pro/process-flow-plan-history.xml | Pro | A subscription's plan history: one row per change of plan, not one per event (Pro; every number is a placeholder) | Constant, Exponential, ProcessFlow |
| samples/pro/process-flow-runway.xml | Pro | A runway that shrinks in bad weather, where landings go before take-offs (Pro). | Exponential, ProcessFlow |
| samples/pro/process-flow-subway-trains.xml | Pro | The subway with real trains: how full do they get, and who is left on the platform? (Pro; every number is a placeholder) | Calculate, Categorical, Constant, Exponential, ProcessFlow |
| samples/pro/process-flow-subway.xml | Pro | A subway of ten stations and three lines: how long do riders take? (Pro; every number is a placeholder) | Calculate, Categorical, Constant, Exponential, ProcessFlow |
| samples/pro/process-flow-timetable.xml | Pro | Flights that land at the times in a timetable and share one taxi-time distribution (Pro; every number is a placeholder) | FlatFile, Lognormal, ProcessFlow, Triangular |
| samples/pro/process-flow-triage.xml | Pro | ProcessFlow with entity attributes: an emergency department with triage priority, as one node (PRO: ProcessFlow). | Calculate, Categorical, Exponential, Gamma, ProcessFlow |
| samples/pro/process-flow-turnaround.xml | Pro | ProcessFlow: a service time that is a scheduled time plus a random extra, in one station (PRO: ProcessFlow, serviceTime, D57). | Exponential, Normal, ProcessFlow, Uniform |
| samples/pro/process-flow-vitals.xml | Pro | A clinic that weighs its patients at every visit and sends those with a BMI of 30 or more to a dietitian (Pro; every number is a placeholder) | Append, Exponential, Gamma, Normal, ProcessFlow |
| samples/pro/roll-die.sgm | Pro | Pro/Import library: roll a die with ANY number of sides. | Calculate, ToInteger, Uniform |
| samples/pro/roll-die.xml | Pro | Pro/Import library: roll a die with ANY number of sides. | Calculate, ToInteger, Uniform |
| samples/pro/shared-state-inventory.xml | Pro | A warehouse with a reorder rule: a feedback loop through SharedState (PRO).  One row = one day. | Append, Calculate, Poisson, SharedState, StateRead, StateWrite |
| samples/pro/software/latency-nominal-lib.xml | Pro | PRO LIBRARY: Nominal network RTT (ms), Lognormal — matches Free network-latency. | Lognormal |
| samples/pro/software/network-latency-imported.xml | Pro | PRO: Network latency with Perturb; nominal path via Import of latency-nominal-lib.xml. | Constant, Import, Lognormal, Perturb |
| samples/pro/software/network-latency-perturbed.xml | Pro | PRO SHOWCASE extension of Free network-latency: | Constant, Lognormal, Perturb |
| samples/pro/software/orders-multi-locale.xml | Pro | EU order stream across three markets, on Faker-built customer pools. | Append, Constant, FlatFile, Lognormal, Mix, Poisson |
| samples/pro/ssn.xml | Pro | Sample SpiceGrinder model: US Social Security Number via the SSN generator (default mode). | SSN |
| samples/pro/state-array-queues.xml | Pro | Six queues in a SharedState array, one served each step (Pro). | Append, Calculate, Poisson, SharedState, StateRead, StateWrite |
| samples/pro/two-dice.sgm | Pro | Pro: one die library, imported twice, rolled as two different dice. | Append, Import |
| samples/pro/two-dice.xml | Pro | Pro: one die library, imported twice, rolled as two different dice. | Append, Import |
| samples/pro/useragent.xml | Pro | Sample SpiceGrinder model: HTTP User-Agent string via the UserAgent generator. | FlatFile, UserAgent |
| samples/pro/vin.xml | Pro | Sample SpiceGrinder model: 17-character Vehicle Identification Number via the VIN generator. | FlatFile, VIN |
| samples/simulation/cash-runway-first-ruin.xml | Free | Simulation 101, lesson 2.2: low point, ruin and the first month below zero (Free). | Calculate, Normal, Redimension |
| samples/simulation/cash-runway-flow-model.xml | Free | Simulation 101, lesson 2.5: is my simulation right (Free). | Normal, ToInteger |
| samples/simulation/cash-runway-one-path.xml | Free | Simulation 101, lesson 2.1: one row, one path (Free). | Calculate, Normal, Redimension |
| samples/simulation/cash-runway-regimes.xml | Free | Simulation 101, lesson 2.4: regimes that last, stress months that come in stretches (Free). | Arrange, Calculate, Geometric, Normal, Pool, Redimension, Sequence, Switch |
| samples/simulation/cash-runway-stress-mix.xml | Free | Simulation 101, lesson 2.3: fat tails and stress months, a mix of calm and stressed months (Free). | Calculate, Mix, Normal, Redimension |
| samples/simulation/cash-runway-stress-t.xml | Free | Simulation 101, lesson 2.3: fat tails and stress months, a Student-t monthly flow (Free). | Calculate, Redimension, StudentT |
| samples/simulation/cash-runway.xml | Free | Simulation 101, lesson 2.2: low point and ruin (Free). | Calculate, Normal, Redimension |
| samples/simulation/claim-severity.xml | Free | Simulation 101, lesson 1.2, contrast example: two claim-severity distributions with exactly the same mean (Free). | Append, Lognormal, Pareto |
| samples/simulation/expression-dispatch.xml | Free | Local variables, a range and argmin in one Recur: join the shortest of four lines (Free). | Append, Bernoulli, Recur |
| samples/simulation/first-simulation.xml | Free | Simulation 101, lesson 1.1: your first simulation (Free). | Triangular |
| samples/simulation/foreach-lines.xml | Free | Eight checkout lines written once: foreach and Replicate (Free). | Append, Bernoulli, Recur, Replicate |
| samples/simulation/inventory-recur-store.xml | Free | Simulation 101, lesson 5.1: one store's stock as state (Free). | NegativeBinomial, Recur |
| samples/simulation/machine-reliability.xml | Free | — | Append, Calculate, Constant, Lognormal, Poisson, Pool, Sequence, Switch, ToInteger, Weibull |
| samples/simulation/markov-agent-breaks.xml | Free | A worker who takes breaks, as a Markov chain.  One row = one 15-minute slot.  Three states, written as the Markov matrix below: | Calculate, Markov |
| samples/simulation/profile-solar-day.xml | Free | A value that follows the clock: solar output through the day and the year, with a cloud level that changes each hour (Free). | Append, Beta, Calculate, Profile, Sequence |
| samples/simulation/rate-schedule-day.xml | Free | A rate that follows the clock: one day of arrivals with a morning and an evening peak, in one-minute steps (Free). | RateSchedule, Recur |
| samples/simulation/recur-cash-runway.xml | Free | Simulation 101, lesson 3.1: the runway of lessons 2.1 and 2.2 with Recur (Free). | Calculate, Normal, Recur, Redimension |
| samples/simulation/recur-lindley-queue.xml | Free | Simulation 101, lesson 3.2: a single-agent queue (Free). | Append, Exponential, Recur |
| samples/simulation/recur-named-battery.xml | Free | A home battery under a month-by-hour tariff, written with named state, named inputs and a table (TODO-129, D40; every number is a placeholder) | Calculate, Recur, Sequence |
| samples/simulation/recursions/fifo-queue.xml | Free | One server, first come first served, in departure-time form. State: s[0] = arrival time of the current | Append, Exponential, Recur |
| samples/simulation/recursions/parallel-servers.xml | Free | Two identical servers sharing one first-come-first-served line (M/M/2). State: s[0] = arrival time of the | Append, Exponential, Recur |
| samples/simulation/recursions/tandem-line.xml | Free | Three single-server stations in a row, first come first served, unlimited waiting room between them. | Append, Exponential, Recur |
| samples/simulation/release-schedule-correlated.xml | Free | Simulation 101, lesson 1.4: correlation changes the answer (Free). | Calculate, Copula, Triangular |
| samples/simulation/release-schedule-student-t.xml | Free | Simulation 101, lesson 1.4: the same correlation with a Student-t copula (Free). | Calculate, Copula, Triangular |
| samples/simulation/release-schedule.xml | Free | Simulation 101, lesson 1.3: dependencies (Free). | Calculate, Copula, Triangular |
| samples/simulation/schedule-risk-uncorrelated.xml | Free | — | Arrange, Calculate, Copula, Triangular |
| samples/simulation/schedule-risk.xml | Free | — | Arrange, Calculate, Copula, Triangular |
| samples/simulation/support-desk-breaks-spread.xml | Free | Simulation 101, lesson 3.5: the same agent as support-desk-breaks.xml with the same 90% availability, but with the absences spread out. | Append, Markov, Poisson, Recur |
| samples/simulation/support-desk-breaks.xml | Free | Simulation 101, lesson 3.5: an agent who takes breaks (Free). | Append, Markov, Poisson, Recur |
| samples/simulation/support-desk-busy-quiet.xml | Free | Simulation 101, lesson 3.4: busy and quiet periods (Free). | Calculate, Geometric, Poisson, Pool, Recur, Sequence, Switch |
| samples/simulation/support-desk-load-50.xml | Free | Simulation 101, lesson 3.3: the utilization cliff (Free). | Append, Exponential, Recur |
| samples/simulation/support-desk-load-95.xml | Free | Simulation 101, lesson 3.3: the utilization cliff (Free). | Append, Exponential, Recur |
| samples/simulation/support-desk-steady.xml | Free | Simulation 101, lesson 3.4, the comparison: the same average load as support-desk-busy-quiet.xml, with no busy and quiet periods. | Poisson, Recur |
| samples/simulation/support-desk-three-state.xml | Free | Simulation 101, lesson 3.5: an agent with three states (Free). | Append, Markov, Poisson, Recur |
| samples/simulation/task-distributions.xml | Free | Simulation 101, lesson 1.2: choosing distributions (Free). | Append, Empirical, Lognormal, Triangular |
| samples/simulation/ticket-backlog.xml | Free | Simulation 101, lesson 3.1: memory between rows (Free). | Append, Poisson, Recur |
| samples/software/daily-traffic-cycle.xml | Free | A daily traffic cycle from one hour counter, using the Calculate sine, comparison and if functions and its output dimension. | Calculate, Sequence |
| samples/software/network-latency.xml | Free | EXAMPLE (Free): Network latency (ms) — Lognormal for right-skewed RTT | Lognormal |
| samples/software/orders-multi-locale-free.xml | Free | FREE-TIER variant of samples/pro/software/orders-multi-locale.xml. | Append, Categorical, Lognormal, Poisson, ToInteger, Uniform |
| samples/software/transaction-volume-profiles.xml | Free | SHOWCASE (Free): Transaction volume by customer profile (retail vs corporate) | Append, Lognormal, Mix, Poisson |

181 samples.
