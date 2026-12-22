# Grounding in the component catalog

Every SpiceGrinder skill must verify component names, parameters, allowed values, and edition tiers against the real component catalog rather than guessing. Guessing a plausible-sounding component or parameter name produces a model that will not load or advice that does not match the build.

## Lookup order

1. **Read the index first, never the full reference.** `docs/Component-Library-Reference.md` is over 200 KB. Start with `docs/Component-Index.md` in the user's SpiceGrinder repo checkout (check memory for a configured default location first): one line per generator, filter, and business object with its tier (`Free` or `Pro`), one-line summary, and exact line span in the reference.
2. **Inspect only the components you need (or that appear in the model).** Use whichever live or ranged source is quickest:
   - CLI: `list --component NAME --json` (live from the installed build's annotations);
   - MCP: `list_components` with `component: "NAME"` (live from the connected server's registry; its short index is `list_components` with `index: true`);
   - Docs: read only that component's line span in `docs/Component-Library-Reference.md`. For sections over 20 KB (such as `ProcessFlow`), the index lists sub-parts at the bottom -- read the general part first and then only the sub-parts you use.
3. **Fallback when the repo checkout is missing.** If the checkout is not at the expected path, ask the user where their checkout lives before falling back to the bundled snapshots at `references/component-index.md` and `references/component-catalog.md` (the index line spans point into the latter). Whenever you fall back to the bundled snapshots, tell the user explicitly that they are a point-in-time copy and may be missing components added since.
4. **Chat-only / MCP-only hosts (no local files).** If there is no local repo or file access and a `spicegrinder` MCP server is connected, call `list_components` with `index: true` for the index (name, tier, category and a one-line summary of each component), then with `component` for each component you use or inspect. Do not call it with no arguments: that returns full detail for every component, the whole catalog. A server older than 2.0 has no `index` mode and returns full detail anyway (the result then has no `"index": true`); in that case use only the names, tiers and descriptions from it, and still ask for `component` before relying on a component's parameters. It reads live from the running registry with no staleness risk.

## Edition discipline

While reading the index, note each candidate's tier (`Free` vs. `Pro`):
- Unless the user has confirmed Pro access (or the skill itself is Pro-only, such as `extend-spicegrinder`), prefer a Free-tier match when building or fitting models.
- Only recommend a Pro-only component when no Free-tier equivalent exists, and explain plainly why the Pro component is necessary.
