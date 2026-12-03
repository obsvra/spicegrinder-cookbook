# Correlation, hard rules, mixtures, and perturbation

Part of the `fit-model-to-sample` skill: read this in steps 3, 5, and 6 when numeric columns are correlated or constrained by rules, when a single distribution fails and needs a mixture or `CopulaMixture`, or when patterned outliers call for `Perturb`.

## Correlated numeric columns and hard rules (step 3)

Two or more numeric columns that are genuinely correlated (e.g. height and weight, or any pair with real covariance) lose that relationship if modeled as independent per-column distributions -- the synthetic data would look right column-by-column but fall apart the moment someone checks the relationship between them. Compute pairwise correlation (or a full covariance matrix for more than two columns) across the numeric columns before committing to independent fits. Where a real correlation exists, keep it:

- **Roughly jointly normal:** use SpiceGrinder's `MultivariateNormal` generator.
- **Skewed, bounded, or discrete (the usual case):** use `Copula`:
  1. Fit each column on its own as in step 2. Valid `Copula` inputs are any univariate generator, including a `Mix`, a `Truncate`, or an `Empirical`, and a `Calculate` that only shifts, scales, or negates one (such as a Gamma tail starting at 5 with `y[0] = x[0] + 5` or returns as `y[0] = -x[0]`). Any other `Calculate`, including `round()`, cannot be a `Copula` input -- round *after* the `Copula` instead.
  2. Wire those fits in as the `Copula`'s inputs and give it a `correlation` matrix.
  3. Measure the rank (Spearman) correlation `rs` for each pair (it does not depend on each column's marginal shape) and convert it with `r = 2 sin(pi rs / 6)`.
  4. **Tail dependence:** if the columns' extremes happen together (the largest values in one column tend to come in the same rows as the largest in the other, more often than correlation alone explains), add `df` (try 3 to 10) for a Student-t copula.
  5. **Non-positive-definite matrix:** if `Copula` rejects the matrix as not positive definite, the pairwise estimates are inconsistent; shrink the off-diagonal values slightly toward 0 until it loads.
- **Non-monotonic curves:** when one column follows another along a curve that rises and then falls (or otherwise changes direction), which no correlation expresses, derive it with `Calculate` (a regression) plus noise fitted to the residuals instead.
- **Hard rules between columns:** check for invariants that hold in every row, which correlation alone won't reproduce -- one column never below another (items shipped never exceed items ordered), a ratio that stays in a fixed range, or a total that equals the sum of its parts. Build every hard rule directly into the model: generate one column, then derive the other from it with `Calculate` (for example, the smaller column times a factor of at least 1). A correlated pair only follows a rule most of the time.

## Mixtures and sub-populations (step 5)

A column that resists a single clean distributional fit may actually be several distinct sub-populations mixed together (e.g. two customer segments with different purchase-amount distributions). Check whether splitting the data (by another column, or by a bimodal/multimodal shape in the fit itself) produces cleaner per-group fits before concluding the column just doesn't fit anything. The same holds for groups of columns: points that clump into a few separate clusters (earthquake locations along fault lines, delivery addresses around depots) are a `Mix` of several `MultivariateNormal`s, one per cluster, not one wide normal.

Search for sub-populations with a **floor** and a **ceiling**, so the search is thorough without running away:
- **Floor (always check):** for every column that fails a single fit, try splitting it by each categorical column with about 20 or fewer values, and try a two- and three-part mixture on the column itself. For each correlated group of columns from step 3, check whether the points clump into clusters.
- **Ceiling (stop here):** split at most two levels deep (split once, then split one resulting group once more, no further). Use no more than about 5 parts per mixture of single columns or small groups. Give each part at least 5% of the rows (and no fewer than about 100 rows), because smaller groups fit noise. Keep a split only if the parts fit clearly better than the whole did (a lower KS statistic or a better information criterion such as BIC), and stop when another split stops helping.
- **Document it:** in your notes, list the splits you tried and why you stopped, so the user can go further by hand.

### Many correlated columns (Pro): `CopulaMixture`

When a group of many columns passes column by column and pair by pair but the rows are still easy to tell from real ones (a classifier two-sample test well above 0.5), the dependence changes across the data: regimes with their own joint shape.

- Fit a `CopulaMixture` with `scripts/fit_copula_mixture.py sample.csv parts.csv [--discrete COLS] [--entity ID]` and give the model `<CopulaMixture name="..." file="parts.csv"/>`.
- The script clusters rows on normal scores, chooses the number of parts by BIC on held-out rows up to a ceiling that scales with the rows (`n / 2,000` parts, at least 5, at most 50), merges parts too small to fit, and writes each part's weight, rank correlation (converted as `2 sin(pi rs / 6)`), and quantile tables.
- Pass `--entity` when rows share entities or episodes, so the popular-value rule counts distinct entities/episodes.
- In your notes, report the chosen `k` and the classifier two-sample test before and after.
- **Stop there.** Some data can't be fitted closely without the model replaying it: high-dimensional data sitting on many thin clusters (such as anonymized PCA components of card payments) would need so many tiny parts, or such fine conditional models, that synthetic rows sit right next to real records. Don't raise the part count past the ceiling, and don't reach for a vine copula or a column-by-column generator to close the gap. Tell the user what the classifier test still shows, and that closer than this would be a replay (see `references/review-guide.md`, Privacy).

## Patterned outliers -> `Perturb`, not a second mixture (step 6)

After accounting for mixtures (step 5) and spikes (step 2 -- exact repeated values are spikes, handled there, not perturbation), examine what's left. If the remaining outliers follow a describable, consistent pattern relative to the base distribution (e.g. a fixed offset, a scaled variant, sustained multi-row episodes detected via autocorrelation/runs analysis, or systematic noise around an otherwise-clean fit), use SpiceGrinder's perturbation filter (`Perturb`) wrapping the base generator -- not a new, separate mixture component. Reserve `Mix` for genuinely distinct sub-populations and `Perturb` for structured noise or episodes on top of one.
