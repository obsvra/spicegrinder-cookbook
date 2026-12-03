# Numeric fitting: spikes, popular-value grids, and heavy tails

Part of the `fit-model-to-sample` skill: read this in step 2 whenever a numeric column has repeated exact values (spikes, floors, price/quantity grids) or a long right tail that a single distribution cannot match in both the bulk and the upper percentiles.

## Exact-value spikes vs. chance repeats

**Before fitting any numeric column, count its most frequent exact values.** A single value holding a notable share of the rows (say 1% or more) *and* appearing at least 10 times is a spike, and a continuous distribution will never produce it -- no matter where it sits in the range.

- **The count matters as much as the share:** in a small sample, a value seen 2 or 3 times can pass 1% by chance alone. A column recorded to cents, with a few hundred rows, almost always has a few values that repeat by coincidence (200 amounts spread over a few thousand likely cent values give two or three such pairs). Those repeats are noise, not spikes: fit them with the rest, and don't copy them into the model.
- **Look inside the bulk, not just at the edges:** spikes inside the bulk are easy to miss because they don't look like outliers -- a default a system records when the real value is unknown (a form that fills in 30 minutes when nobody enters a duration), a fixed or list price (a subscription at 9.99), quantities people choose in round or standard amounts (ages reported as 40, 45, 50; order sizes of 10 or 100), or exact zeros.
- **How to model spikes:** model each spike as a `Constant` inside a `Mix` with the continuous fit, weighted by its observed share, and fit the continuous part to the remaining rows only. For an integer-valued column whose rows concentrate on a handful of values, skip the continuous fit altogether and use a weighted set of those values.
- **Watch for a spike at a floor that is really the start of a discrete stretch:** counts often start at a floor (a suppression threshold such as CMS publishing no row with fewer than 11 beneficiaries, or a minimum order). If the values just above the floor are also frequent whole numbers (11, 12, 13... each holding several percent), a single `Constant` at the floor only moves the mismatch to the next value, because the continuous part spreads its mass between the integers. Check the next few values after placing a spike. If they're frequent too, model the whole near-floor stretch as one weighted set of those values (see popular-value grids below), up to where the counts thin out, with the continuous fit for the rest. Round the continuous part to whole numbers too.

## Popular-value grids (limited numeric replay)

Some measurement columns sit on a grid of popular exact values rather than spreading smoothly: fares and prices (standard fares, list prices, whole dollars), magnitudes recorded to 0.1, quantities sold in pack sizes. A continuous fit can't produce those exact values.

When the repeated values in such a column together cover a large share of its rows, model the popular ones the way spikes are modeled:
- One `Empirical` holding each value that appears in **at least 0.2% of the rows and at least 10 times** (when rows share entities or come in episodes, such as a customer's orders or one fraud attack's retries, **at least 10 distinct entities or episodes**: one attack repeating 99.99 twenty times is one event, not a popular price), weighted by its observed share, inside a `Mix` with the continuous fit for the remaining rows.
- Round the continuous part to the data's own precision with `Calculate` (`y[0] = round(x[0] * 100) / 100` for cents).
- **Large lists (Pro):** when a Pro model's popular-value `Empirical` list grows large (tens or hundreds of values), `tabulate --extract <model file>` (`ModelTablesApp`) moves it cleanly into a companion CSV + `FlatFile` without changing generation or `Copula` compatibility.

This copies real values into the model, so it is allowed **only under all of these rules**:
- **Purely numeric measurements only:** amounts, prices, counts, durations, sizes, physical readings.
- **Never anything that could even remotely be PII:** no identifiers of any kind (account, phone, ZIP or postal, NPI, SSN, member or claim numbers, even when they look like plain numbers), no dates or times, no ages or other attributes of a person, no free text. When in doubt, don't replay; fit the column instead, and use the `pii-audit` skill if the sample may hold personal data.
- **Classification codes are categories, not identifiers:** a code that names a *kind* of thing shared by many records -- a procedure code (HCPCS, CPT), a provider specialty, a product category, a diagnosis group -- identifies no one, so its observed values and frequencies may go in a `Categorical` or weighted table like any other category (step 4). The test is whether a value points to one person, account or place; a code that does (a member ID, a device serial) is an identifier, whatever it's called.
- **Popular values only:** never a value below those thresholds, so a rare value that could single out a record never reaches the model.
- **Say so in your notes:** list every column you replayed, how many values, what share of rows they cover, and why the column is safe to replay.

## Heavy tails: splice a body and a tail

Some columns have a bulk that one distribution fits well and a long right tail that it doesn't: payments, charges, counts per provider, claim sizes, file sizes. Fitting a single `Lognormal` or `Pareto` to the whole column forces a trade: fit the bulk (maximum likelihood, good KS) and the p95/p99 come out far off, or match the tail quantiles and the bulk KS gets worse. Splice instead, so each part is fitted only to its own region:

1. **Choose a threshold `u`** where the tail starts: where a log-log plot of the largest values (log of value against log of the fraction of rows at or above it) turns into a straight line, or failing that the 90th–95th percentile. Keep at least about 100 rows above `u`.
2. **Body:** fit a distribution (`Lognormal`, `Gamma`, `Weibull`) to the rows below `u` only, and cap it at `u` with `Truncate` (`max` = `u`, the default `truncate` mode, which redraws rather than piling values at `u`).
3. **Tail:** fit a `Pareto` with `scale` = `u` to the rows above `u` only. Its `shape` by maximum likelihood is `n / sum(log(x / u))` over those `n` rows; a shape at or below 2 means the tail is heavy enough that its variance is effectively unbounded, so check the output's largest values against the sample's.
4. **Join them** with a `Mix` weighted by the observed shares below and above `u`.
5. **Integer counts:** round the result (`Calculate` or `ToInteger`), and if the column has a hard minimum (a suppression floor, such as counts under 11 never appearing), set the body's `Truncate` `min` to it.

The spliced column is still a distribution, so it can be a `Copula` input (step 3). Check it with `compare` like any other: the tail percentiles should now be close without the KS getting worse.
