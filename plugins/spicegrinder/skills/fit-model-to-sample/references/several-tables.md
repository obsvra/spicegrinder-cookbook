# Several tables: a database

Part of the `fit-model-to-sample` skill (paths are relative to the skill folder). Each table is still fitted with the skill's steps 2-6; this guide changes the plan, the composition (step 7) and the check (step 8).

A database sample is several tables tied together by keys: orders point at customers, order lines at orders and products, an employee at a manager. A synthetic copy is only useful if it keeps those ties. Every key is unique, every reference points at a row that exists, the number of children per parent looks like the sample's, and values that depend on the parent row (a date after the parent's, a price looked up from the product) still hold. Fitting each table on its own gets none of that. A SpiceGrinder model makes one table, so a database is a **chain of models, one per table, run in order**: each child model reads its parent's finished output. A small script drives the chain.

1. **Profile the keys first.** Run `python3 scripts/relational_profile.py profile <sample folder> --out profile.json`. It lists:
   - each table's key (a single column, or a unique pair);
   - the foreign keys, including references to the same table (a tree or a chain) and the share left blank;
   - the order to generate the tables in;
   - children per parent for each foreign key: the share of parents with none, the mean, p50, p90, the maximum, and how much of the total the top 10% of parents hold;
   - pairs that never repeat (no product twice in one order);
   - rules between a child and its parent that hold in every row: a child date on or after a parent date, a value equal to the parent's (a lookup), a parent value equal to the sum over its children, or two references to the same table that never meet (a project's owner is never one of its assignees: exclude the owner when you draw the assignees).

   The candidates are inferred from the data, so confirm each one. Names that differ, or a small integer column, can match by chance. A rule marked `rule?` ("equal in 61% of rows") means something explains the other rows. Find it: usually it's an attribute of the parent or the grandparent (a discount for one customer segment).

2. **Plan the chain.** One model per table, in the profile's order. A driver script (`generate.sh`) takes the scale factor and does the following:
   - runs each model with `Grind`, with `--count` and `--declare` values worked out from the previous step's output;
   - writes each table's **working file**: numeric, with the hidden columns the next step needs (an entity's number of children, an attribute a grandchild depends on, a popularity weight);
   - writes the final CSVs in the sample's format at the end.

   Parent tables are sized by the scale factor. Child tables get their size from the fitted children per parent, never fixed. Decide which reference tables grow with the scale (more products, or the same catalog ordered more often) and say so in your notes. Check popularity at the largest scale requested, because the top-10% share moves when a catalog grows.

3. **Parent tables.** Fit each one as a single table (steps 2-6). For each foreign key pointing at it, add its **number of children** as a hidden column. Fit it from the profile's children per parent, including the share with none: a `Mix` of `Constant` 0 and a count distribution, or an `Empirical` of 0, 1, 2, .... Fit it over all parents, not only those with children. If it depends on a parent attribute (segment) or on tenure, use `Switch` or `Draw`, as in "entities repeated across rows" above. Make keys with `Sequence`, with the sample's gaps if it has them (step 1 plus an occasional extra step).

4. **Child tables: read the parent in order.**
   - Read the parent's working file with `FlatFile` (`mode="sequential"`, `skipHeader="true"`).
   - Skip parents with no children with `Truncate` (`min="1"`, `indexes` = the count column). Over a sequential file each redraw pulls the next row, so `Truncate` works as a row filter; `maxAttempts` must exceed the longest run of skipped rows.
   - Put `Pool` (`countColumn` = the count column, `interleave="1"`) over the filtered rows. `Pool` needs a count of at least 1, which is why the filter comes first.
   - Join the row-level columns with `Append`, and pass `Grind --count` the sum of the count column.

   The parent's columns arrive in the same row, so values that depend on the parent are ordinary expressions. Examples: `Switch` keyed on the parent's segment for quantities, a date that is the parent's date plus a fitted lag, or `max(parent date, ...)` for a date that must follow two parents. Number children within a parent (line 1, 2, ...) with a `Recur` that counts and resets when the parent key changes, or in the driver.

5. **A second parent: draw it.** A child with two foreign keys reads one parent in order and draws the other (the product on an order line, the employee on an assignment).
   - **Popular parents:** use a weighted `FlatFile` over that parent's working file (`mode="weighted"`, `weightColumn` = a hidden weight column). Fit the weights from the profile's children per parent, matching its top-10% share. The drawn row brings the parent's values with it, such as `list_price`.
   - **Lookup by key:** when the key is already in the row, `Calculate` with `tables="P: file=parents.csv"` gives `P(key, column)`, an exact lookup. The table's first column holds the keys and its first row the column keys.
   - **A grandparent's attribute:** copy it into the parent's working file so the grandchild sees it (the customer's segment onto each order, for the discount on its lines).

6. **No repeats within a parent** (a unique pair in the profile). No component draws without replacement within a group. Either:
   - check in the driver and regenerate only the repeated rows with a new seed, until none are left; or
   - for picks from a known list, walk it with a stride: the t-th child takes member `(start + t * step) mod n` with `step` coprime to `n`, which visits distinct members.

   Say which one you used in your notes.

7. **Values that come from the children** (an order's subtotal as the sum of its lines). The parent is generated before its children, and no component adds the children back up into it. Compute the sum in the driver after the children exist. Then compute the values that follow from it (shipping fee, total) from the sum, in the driver or in a last model over the parent's file.

8. **References to the same table** (a department tree, a management chain). Generate top down, one level at a time. Each level reads the level above in order and uses `Pool` with that level's fitted number of reports, like any parent and child. The result is a tree by construction: no cycles, and a manager always has an earlier key. Roots get a blank reference, matching the profile's blank share.

9. **Ordering and numbering.** `Grind` writes rows in generation order. Keys that rise with a date (order ids by order date) need a sort and then a renumber in the driver. Do it **before** any child reads that table. If keys change later, remap every reference through the same table.

10. **Keep the driver to bookkeeping.** SpiceGrinder draws every random value, so one seed reproduces the database. The driver sorts and numbers rows, computes sums, runs the redraw loop, drops hidden columns, and renders day numbers as dates and numbers as text codes (`SKU-00017`, kept as text with its leading zeros). List what the driver does in your notes.

11. **Check the database, not just the tables.** Run `python3 scripts/relational_profile.py check <sample folder> <output folder> --profile profile.json` on the output at scale 1 and at the largest scale requested.
    - It fails on any key that repeats, any reference that doesn't resolve, any loop in a self-reference, any repeated unique pair, and any rule from the profile that no longer holds.
    - It also prints children per parent beside the sample's values, so you can see where the fit drifted.
    - Also run `compare` (step 8) on each model that can run alone, and compare the final CSVs with code for the others.
    - Include both reports with the models.

The privacy rules are unchanged. Children-per-parent tables are counts, but the rule of at least 10 entities still applies to anything that ties values to an entity. In your notes, list what the chain cannot reproduce. Today that is anything that needs a sum, a sort or a draw without replacement inside SpiceGrinder itself.
