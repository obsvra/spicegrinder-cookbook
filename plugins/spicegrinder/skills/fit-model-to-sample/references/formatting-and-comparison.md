# Business-object formatting, reference tables, and `compare` checks

Part of the `fit-model-to-sample` skill: read this in steps 4 and 8 when mapping composite/identifier columns to business objects, picking bundled reference tables, or verifying formatting and distributions with `compare`.

## Business objects, `Extract`, and bundled reference tables (step 4)

- **Composite business objects + `Extract` (Pro):** match on what a column contains, not on a single component name. `Address` produces one mutually consistent address (house number, street, optional unit, city, state, ZIP) and `PersonAssembler` produces one name from gender, given name, and surname sources. Each emits a single formatted output (`2607 Chestnut St, Woodville, VA 22749`), fitting a sample that keeps the whole value in one column. When the sample splits it across separate columns (street, city, state, ZIP; or first and last name), follow the composite with `Extract` (Pro), which replaces it in place with the named fields, one column each:
  - Address: `fields="streetLine,city,region,postalCode"` (`streetLine` is number, street, and unit together; `postalCode` stays text with leading zeros kept)
  - Name: `fields="givenName,surname"`
  - The catalog lists every business object's fields; `formatted` keeps the whole value alongside fields. Use `Arrange` to put the resulting columns in the sample's exact order.
- **Direct identifier business objects:** `NPI`, `Phone`, `Email`, `SSN`, `EIN`, `RoutingNumber`, `CreditCard`, `IBAN`, and `VIN` each produce valid identifiers of their kind. Before concluding "no component builds this", search the catalog's descriptions for the column's content.
- **Use the largest bundled reference table for each source:** some reference tables ship in two sizes -- 100-entry unweighted demo files (`samples/pro/surnames.csv`, `male_names.csv`, `female_names.csv`) and 1,000-entry frequency-weighted files (`surnames_weighted.csv`, `male_names_weighted.csv`, `female_names_weighted.csv`, used by `samples/pro/person-name-usa-*.xml`). Always use the weighted ones with `mode="weighted"`. With 100 names, a 5,000-row sample can't have more than 100 distinct values and `compare` will flag the cardinality gap as high. Even 1,000 weighted names have lower distinct-value cardinality than a large real population, so list that ceiling under limitations; replaying real names isn't an option for closing the gap. Before picking any bundled file, list `samples/pro/` and compare the files' header comments.

## Running `compare` and fixing format mismatches (step 8)

Run SpiceGrinder's `compare` tool on the model and the sample:
- CLI: `compare --seed 1 model.xml sample.csv` (from the folder the model's data paths are relative to; pass `--json` for a machine-parseable report).
- MCP: call `compare_to_sample` for the same JSON report.
- Older SpiceGrinder without `compare`: generate a few thousand rows with `Grind` and run the same statistical and format comparisons with code rather than by eye.

`compare` generates as many rows as the sample has and checks each column: value formatting, shares of frequent exact values (spikes from step 2), distributions and tail percentiles (judged against sampling noise), category frequencies, identifier values copied from the sample, and correlations from step 3. Exit code 1 means a high-severity difference. Fix what it reports and re-run until clean; include the final report with the model.

### Common formatting traps to fix before finishing

Format is the easiest thing to get wrong and the hardest to spot:
- **Identifier-like text columns:** ZIP codes (`02134` printed as `2134.0`), account numbers (`00731` losing leading zeros), or alphanumeric codes (`AB12`) must be generated as **text**, not numbers. String values are Pro-only; on Free, tell the user such a column cannot be reproduced faithfully.
- **`FlatFile` `textColumns`:** any `FlatFile` holding identifier-like columns must list them in `textColumns` (0-based indexes, or header names with `skipHeader="true"`). Otherwise any cell that looks numeric is parsed as a number, quoted or not, and `02134` comes back as `2134.0`.
- **Whole numbers (`ToInteger`):** numbers read from a table and most generator output print with a decimal point, so an integer count, quantity, or ID (`12` in the sample) prints as `12.0` unless the chain ends in `ToInteger` (`mode="round"`, with `indexes` naming just those columns).
- **Exact precision & spike preservation:** match the sample's decimal places and verify that every spike from step 2 still holds its share in the final output -- a downstream filter can shift an exact value off its spike.

### Manual review guide and no-install honesty

- After `compare` passes, walk through `references/review-guide.md` (the same guide users get): it lists what `compare` cannot judge (repeated entities, extreme tails, unexplained spikes, rules between columns, small groups). Use it both to audit your own model and to write the model-specific "What to review by hand" section of your report.
- **No SpiceGrinder reachable (no install and no connected MCP server):** you cannot run `compare` or the `Grind` fallback. Say plainly that the fit has not been checked against the sample, give the user the exact `compare --seed 1 <model file> <sample file>` command to run once SpiceGrinder is installed, and never present your own estimate of fit quality as a measured result.
