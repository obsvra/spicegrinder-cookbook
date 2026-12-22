# Component index

Generated with `Component-Library-Reference.md` by `list --markdown docs/Component-Library-Reference.md --write`; do not edit. Read this first, then only the sections of the components you will use: **Lines** is where each one's section (parameters, defaults, notes) sits in `Component-Library-Reference.md` (in a skill, `references/component-catalog.md`), so read just those lines. With SpiceGrinder installed, `list --component NAME --json`, or the MCP tool `list_components` with `component`, gives the same from the build you are running. A section over 20 KB is also listed by part at the end, so you can read its general part and then only the parts you need.

113 components: 56 generators (no inputs), 57 filters (they take inputs).

## Generators

| Component | Tier | What it does | Lines |
|---|---|---|---|
| Bernoulli | Free | Single trial with success probability p (1 = success, 0 = failure) | 12-19 |
| Beta | Free | Beta distribution on (0, 1) with shape parameters alpha, beta | 21-29 |
| Binomial | Free | Number of successes in n independent trials with success probability p | 31-40 |
| Categorical | Free | Single weighted draw over k discrete categories, emitting the drawn 0-based index | 42-49 |
| ChiSquared | Free | Chi-squared distribution with df degrees of freedom | 51-58 |
| Constant | Free | Emits the same fixed value on every observation | 60-68 |
| Dirichlet | Free | k-dimensional random point on the probability simplex (each component in [0,1], summing to 1) | 70-77 |
| Empirical | Free | Samples from an explicit list of values, optionally weighted | 79-86 |
| Exponential | Free | Exponential distribution (waiting times / inter-arrival) | 88-96 |
| FDistribution | Free | F distribution (d1 numerator, d2 denominator degrees of freedom) | 98-106 |
| Gamma | Free | Gamma distribution (shape, scale) | 108-117 |
| Geometric | Free | Number of trials until the first success (support starts at 1) | 119-126 |
| Gumbel | Free | Gumbel (Type I extreme value) distribution (location mu, scale beta) — models the distribution of a maximum | 128-136 |
| Hypergeometric | Free | Successes drawn sampling `draws` items without replacement from a finite population | 138-148 |
| InverseGaussian | Free | Inverse Gaussian (Wald) distribution (mean mu, shape lambda) — positive, right-skewed | 150-158 |
| InverseWishart | Free | Random k x k covariance matrix, the standard conjugate prior for MultivariateNormal's covariance | 160-168 |
| Laplace | Free | Laplace (double-exponential) distribution (location mu, scale b) — sharper peak, heavier tails than Normal | 170-178 |
| Logistic | Free | Logistic distribution (location mu, scale s) — smooth, bounded-tail noise | 180-188 |
| Lognormal | Free | Lognormal distribution (mu, sigma of the underlying normal) | 190-198 |
| Markov | Free | Discrete-state Markov chain from a transition matrix, emitting the state index each row | 200-211 |
| Multinomial | Free | trials draws across k weighted categories, emitting a k-dimension vector of per-category counts | 213-221 |
| MultivariateNormal | Free | Multivariate Normal: independent (diagonal) or fully-correlated (covariance/Cholesky) | 223-233 |
| NegativeBinomial | Free | Over-dispersed count distribution (dispersion r, success probability p) for when Poisson is too tight | 235-244 |
| Normal | Free | Normal (Gaussian) distribution | 246-254 |
| Pareto | Free | Type I Pareto distribution (scale xm, shape alpha) for severity/long-tail modeling | 256-264 |
| Poisson | Free | Poisson distribution with rate lambda | 266-276 |
| Polynomial | Free | Evaluate a polynomial at x (constant, sequence, or uniform) | 278-290 |
| Profile | Free | The value of a profile that follows the clock at each step (solar output by hour, a load shape, a price by month, a temperature), step or linear, repeating, optionally times a second profile | 292-314 |
| QuantileTable | Free | A continuous distribution from a quantile table (p:x pairs) or a raw sample, interpolated linearly; a smooth marginal for Copula | 316-328 |
| RateSchedule | Free | The number of events in each step of a rate that follows the clock (a day with a morning and an evening peak): a Poisson count whose mean is the integral of the rate over the step | 330-346 |
| Sequence | Free | Simple arithmetic sequence (start, step) | 348-356 |
| Skellam | Free | Difference of two independent Poisson variables (P1 - P2); can be negative | 358-367 |
| StudentT | Free | Student's t distribution with df degrees of freedom (heavier-tailed than Normal) | 369-376 |
| Triangular | Free | Triangular distribution (min, mode, max) | 378-387 |
| Uniform | Free | Uniform random doubles in [min, max) | 389-397 |
| VonMises | Free | von Mises distribution (mean angle mu, concentration kappa) — circular analog of Normal | 399-407 |
| Weibull | Free | Weibull distribution (shape k, scale lambda) | 409-417 |
| Wishart | Free | Random k x k covariance matrix (df degrees of freedom, k x k scale matrix), row-major output | 419-427 |
| Zipf | Free | Finite Zipf distribution over ranks 1..n, probability proportional to rank^-s | 429-437 |
| CollaborationBeacon | Pro | Example component (not covered by the 1.0 compatibility promise): mutable counter usable as a normal generator or a Collaborate target -- collaborate() reads current state without advancing it | 439-450 |
| CopulaMixture | Pro | Many-part mixture of copulas read from a parts file the fit writes: regimes, each with its own weight, correlation and per-column quantile tables | 452-466 |
| Database | Pro | Sample rows from a database table/query | 468-483 |
| EIN | Pro | Generates a US Employer Identification Number, real assignable prefixes only | 485-490 |
| FhirIdRegistry | Pro | Mints unique &lt;prefix>-&lt;n> ids from one shared counter via the Collaborate channel, so every resource in a model gets a distinct id | 492-499 |
| FlatFile | Pro | Sample rows from a CSV file (sequential, unweighted, or weighted) | 501-520 |
| IMEI | Pro | Generates a 15-digit mobile device IMEI with a real Luhn check digit | 522-527 |
| Import | Pro | Load a sub-model from another XML file as a reusable library | 529-540 |
| IPAddress | Pro | Generates an IPv4 address, real public unicast space by default | 542-551 |
| IPv6Address | Pro | Generates an IPv6 address, real public unicast space by default | 553-562 |
| Mixture | Pro | Example component (not covered by the 1.0 compatibility promise): single-node weighted mixture, component specs inline instead of separate nodes + Mix | 564-573 |
| NPI | Pro | Generates a US National Provider Identifier, Luhn-valid per the CMS NPI Final Rule | 575-584 |
| RoutingNumber | Pro | Generates a US ABA routing transit number with a valid weighted mod-10 check digit | 586-593 |
| Rows | Pro | Read a table made earlier in the same database (in order, a weighted or unweighted draw, or dealt by a count per row) | 595-628 |
| SharedState | Pro | Named numeric cells that separate parts of a model read and write; a read sees the value as of the end of the previous row | 630-645 |
| SSN | Pro | Generates a US Social Security Number, real allocatable range by default | 647-656 |
| StateRead | Pro | Emits the current value of chosen SharedState cells (as of the end of the previous row) | 658-667 |

## Filters

| Component | Tier | What it does | Lines |
|---|---|---|---|
| Append | Free | Concatenates DataPoints from multiple inputs into one Observation | 671-678 |
| Arrange | Free | Outputs the listed input DataPoint indices in the listed order: exclude, reorder or duplicate columns | 680-689 |
| Calculate | Free | Arithmetic expressions over input observation | 691-708 |
| ConditionalNormal | Free | Draws the rest of a multivariate normal vector given its first columns (an upstream input): features that drift with an upstream value | 710-722 |
| Copula | Free | Correlated columns with arbitrary marginal distributions (Gaussian or Student-t copula) | 724-737 |
| Distinct | Free | Draws without replacement within a group: no value twice for the same key (no product twice in one order) | 739-758 |
| Draw | Free | One draw per row from a library distribution whose parameters are computed from the input row | 760-773 |
| Mix | Free | Weighted random selection among input generators | 775-783 |
| Pool | Free | Reuses each entity (a provider, a customer, a vehicle) on several rows: draws it once, then emits it on a fitted number of rows | 785-800 |
| Recur | Free | Carries numeric state from row to row: new state from the previous state s[i] and input x[i] | 802-828 |
| Redimension | Free | Reshapes a single input stream to a new output dimension | 830-837 |
| Replicate | Free | Pulls its input count times per row and joins the results: count independent draws of one generator | 839-850 |
| Summarize | Free | Reads many rows and writes one row of measures per group of them: per block of rows, per run of a key, or per episode | 852-870 |
| Switch | Free | Picks a branch by one column's value and appends that branch's columns, so later columns can depend on earlier ones | 872-886 |
| ToInteger | Free | Converts numeric DataPoints to IntDataPoint via a rounding mode | 888-896 |
| Truncate | Free | Bounds a numeric generator's output to [min, max] via redraw (truncate) or clamp (censor) | 898-909 |
| Until | Free | Passes the input's rows through and ends the stream at the first row where a condition holds | 911-920 |
| Address | Pro | Assembles a real city/region/postal code source and a real street-name source into a street address (US and Canadian data bundled) | 922-941 |
| BusinessDay | Pro | Generates a US federal business day (weekday, non-holiday) from a year input | 943-953 |
| CollaborationWatcher | Pro | Example component (not covered by the 1.0 compatibility promise): combines its own input with one or more Collaborate targets' current values | 955-964 |
| CompanyName | Pro | Generates a business/company name from a [word1, word2, suffix] input | 966-975 |
| Convert | Pro | Deserialize an upstream string into a typed ISerializable business object, wrapped in an ObjectDataPoint | 977-987 |
| CreditCard | Pro | Generates a credit card number from a network/BIN input, fully random by default | 989-1003 |
| Date | Pro | Generates a calendar date from a year input, uniform over that year's days | 1005-1017 |
| Demographics | Pro | A person drawn from a real town's census population: town, county, sex, age, race, Hispanic origin and household income | 1019-1035 |
| DomainName | Pro | Generates a domain/website name from a [word, tld] input | 1037-1047 |
| Email | Pro | Builds an email address from a real domain source, plus a name source (default) or random words | 1049-1064 |
| Extract | Pro | Replace a composite dimension (Address, Person, Email, Phone, CreditCard, or a Convert result) with its named fields, one output dimension each | 1066-1077 |
| FhirBloodPressureRender | Pro | Renders a FHIR R4 blood-pressure Observation (LOINC 85354-9 Blood pressure panel with all children optional; components 8480-6 Systolic blood pressure and 8462-4 Diastolic blood pressure), the shape the official validator's bp profile requires | 1079-1090 |
| FhirBundleAssembler | Pro | Assembles a FHIR R4 Bundle from one Patient render and any number of resource renders, pulled once each in order | 1092-1101 |
| FhirClaimRender | Pro | Renders a FHIR R4 Claim with one billed line and the charge the model gives; also a Collaborate target for FhirExplanationOfBenefitRender | 1103-1128 |
| FhirConditionRender | Pro | Renders a FHIR R4 Condition with an ICD-10-CM diagnosis code from CDC's code set, referencing a patient (and optionally an encounter) via Collaborate | 1130-1152 |
| FhirEncounterRender | Pro | Renders a FHIR R4 Encounter resource: class, period, patient, and optional practitioner, location and organization references; also a Collaborate target | 1154-1174 |
| FhirExplanationOfBenefitRender | Pro | Renders a FHIR R4 ExplanationOfBenefit adjudicating the claim a FhirClaimRender rendered last, with the amounts the model gives | 1176-1195 |
| FhirImmunizationRender | Pro | Renders a FHIR R4 Immunization resource with a CDC CVX vaccine code, referencing a patient (and optionally an encounter) via Collaborate | 1197-1218 |
| FhirMedicationRequestRender | Pro | Renders a FHIR R4 MedicationRequest (a prescription) for an RxNorm drug, referencing a patient (and optionally an encounter) via Collaborate | 1220-1242 |
| FhirObservationRender | Pro | Renders a FHIR R4 Observation resource with one numeric value, referencing a patient via Collaborate | 1244-1257 |
| FhirPatientRender | Pro | Renders a FHIR R4 Patient resource; also a Collaborate target other resources can reference by name | 1259-1267 |
| FhirProcedureRender | Pro | Renders a FHIR R4 Procedure with an ICD-10-PCS code from CMS's code set (or an HCPCS Level II code from a table the model supplies), via Collaborate | 1269-1291 |
| GrowthChart | Pro | A child's weight, stature, length, head circumference or BMI drawn from a CDC growth chart (LMS method) by sex and age | 1293-1307 |
| IBAN | Pro | Generates an International Bank Account Number from a country-code input | 1309-1318 |
| ISBN | Pro | Generates a 13-digit ISBN from a real registration-group input | 1320-1329 |
| LifeTable | Pro | Age at death drawn from a life table (bundled: SSA's 2023 period life table) for a living person of a given sex and age | 1331-1347 |
| Lookup | Pro | Draws a row of a CSV table, or of a table made earlier in a database, that matches a column of the row (a city for the row's country, a product's price by its key) and appends its columns | 1349-1379 |
| MACAddress | Pro | Generates a 6-byte MAC address from a real OUI (vendor prefix) input | 1381-1390 |
| Mailbox | Pro | Hand out messages pushed from outside, one per row (the push counterpart of ServiceCall) | 1392-1412 |
| NachaEntryRender | Pro | Renders a NACHA ACH Entry Detail record (type 6) as a 94-character line | 1414-1423 |
| NachaFileAssembler | Pro | Assembles a complete blocked NACHA ACH file from Entry Detail records, with computed trailers | 1425-1445 |
| PersonAssembler | Pro | Assembles a [gender, givenName] source and a surname source into a Person | 1447-1458 |
| Perturb | Pro | Inject disturbance on a timed schedule | 1460-1470 |
| Phone | Pro | Generates a US (NANP) phone number from an area code input, exchange/subscriber fully random by default | 1472-1486 |
| ProcessFlow | Pro | A queueing network: entities arrive, queue for the servers of a station, are served and move on or leave; the output is the event log, one event per row | 1488-1602 |
| ServiceCall | Pro | Wrap a local or remote HTTP service call as a data source or transform | 1604-1615 |
| StateWrite | Pro | Passes its input through unchanged and writes its columns into SharedState cells at the end of the row | 1617-1629 |
| Time | Pro | Generates a time of day from an hour input, uniform over that hour's minutes/seconds | 1631-1641 |
| UserAgent | Pro | Generates an HTTP User-Agent string from a browser/OS input | 1643-1653 |
| VIN | Pro | Generates a 17-character Vehicle Identification Number from a WMI input | 1655-1664 |

## Long sections, by part

A section this long is best read in parts: always the first part (the description, the parameters and the general notes), then only the parts about the features you use.

### ProcessFlow (73 KB)

| Part | Lines | KB |
|---|---|---|
| Description, parameters and general notes | 1488-1570 | 23 |
| Service time by an expression of the attributes | 1572-1572 | 1 |
| The end of a run | 1574-1574 | 2 |
| Starting from a given state (D76) | 1576-1576 | 4 |
| Station groups: choosing among lanes | 1578-1578 | 2 |
| Arrivals that follow the clock | 1580-1580 | 1 |
| The whole service time as an expression | 1582-1582 | 1 |
| Entities with attributes | 1584-1584 | 14 |
| Events at the same clock time are ordered … | 1586-1586 | 2 |
| Batch service | 1588-1588 | 1 |
| State in the service time | 1590-1590 | 1 |
| Vehicles | 1592-1592 | 2 |
| Capacity that follows the clock, breakdowns, giving up and a full line | 1594-1594 | 7 |
| Calendars: business hours and holidays | 1596-1596 | 2 |
| Pools on the clock, who goes first, interrupted services, stocks, traffic mixes by clock | 1598-1598 | 2 |
| Transit networks | 1600-1600 | 9 |
| Not in this version: preemption or any discipline … | 1602-1602 | 1 |
