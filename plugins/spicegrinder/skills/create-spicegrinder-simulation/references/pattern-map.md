# Pattern map: system features to SpiceGrinder primitives

Used in steps 1 and 3 of `create-spicegrinder-simulation`. Always confirm component names, parameters and tiers in the catalog; this file says which primitive to reach for, not what its attributes are. Worked examples are in `samples/simulation/` (Free) and `samples/pro/` (Pro), and in the Simulation 101 lessons under `learn/`.

Companion references in this skill (read only when needed):
- `references/processflow-features.md` — `ProcessFlow` options beyond basic stations/routing/lanes (has a line-range index at the top).
- `references/slot-models.md` — hand-built `SharedState`/`Calculate`/`Recur` slot models for rules `ProcessFlow` cannot express (preemption, custom dispatch).
- `references/expression-and-experiments.md` — `Calculate`/`Recur` expression gotchas, `foreach`, `declare`, `experiment` CLI options, and `Summarize`.

## The decision that comes first: what is a row?

SpiceGrinder is pull-based and each output row is one unit of the run. Everything else follows from the choice.

| Row is | Use when | Primitives | Time |
|---|---|---|---|
| A **time step** (a day, a month) | Stock, cash, backlog, fixed-cycle policies, continuous quantities approximated in steps | `Recur`, `SharedState` | Implicit: row n is step n. Shorter steps cost more rows. |
| A **customer** | One server or a short line of servers, first come first served, the questions are per customer | `Recur` (Lindley or departure-time recursions: `Recur-Patterns.md` in `references/`) | A column you compute; no clock |
| A **time step**, with a hand-built queue and resource model | Anything `ProcessFlow` cannot express (preemption, vehicle rules of your own, positions inside a batch), at a step short against the service times | `SharedState` plus `Calculate` nodes whose shared values are `let` locals (see `references/slot-models.md`) | Implicit: row n is step n; cost grows with the number of steps |
| An **event** or a **departed entity** | Queueing networks: several stations, parallel servers, routing, utilization over time | `ProcessFlow` (Pro) | A clock column, uneven spacing; `output="entities"` gives one row per customer |
| A **path** | Many independent replications of a short horizon in one run | `Recur` with `resetEvery`, then `Redimension` | Block of rows per path |

Do not mix row definitions without a reason: state kept on a time-step row cannot see events that happen between steps.

## Features and the primitive that expresses them

| System feature | Primitive | Notes and limits |
|---|---|---|
| Random inputs (demand, durations, gaps) | The distribution generators (`Poisson`, `NegativeBinomial`, `Exponential`, `Gamma`, `Lognormal`, `Weibull`, `Empirical`, `Categorical`) | Pick from the catalog by the shape of the quantity: counts, positive skewed durations, bounded values. Overdispersed counts: `NegativeBinomial`, not `Poisson`. |
| Related random inputs | `Copula` (any marginals, a correlation matrix), `MultivariateNormal` | Correlated demand across stores, duration with size |
| Mixed populations / regimes | `Mix`; `Markov` for regimes that persist (busy/quiet, healthy/broken) | A `Mix` redraws each row; a `Markov` chain remembers. `Markov` holding times are geometric; other durations pair it with `Pool`. |
| Category-dependent behavior | `Switch` keyed on a category column | One branch per category; every branch has the same number of columns |
| Entities repeated across rows | `Pool` | Entity-level attributes drawn once, the row count per entity |
| A balance carried over time (cash, backlog, queue wait) | `Recur` | State columns `s[i]`, input `x[i]`; assignments read only the previous state. A response that must land in the same row belongs here (or in one `Calculate`), not in `SharedState`. |
| Stock, capacity, or any number that separate parts of the model read and write | `SharedState` with `StateRead` and `StateWrite` (Pro) | Reads see the end of the previous row; every loop has a one-row delay. A cell has at most one `set` writer plus any number of `add` writers. A pipeline of delays (a 3-day lead time) is more cells, one per day in the pipe. |
| A reaction rule (reorder when stock is low, reprice, throttle) | `Calculate` over `StateRead` values, written back with `StateWrite` | State the rule's inputs and their age. A threshold on a one-row-old stock is a different system from one on today's. |
| Queueing network: stations, parallel identical servers, probabilistic routing, FIFO | `ProcessFlow` (Pro) | See below |
| Several copies of the same unit (stores, machines) | A library file with `declare` parameters, `Import`ed once per unit (Pro) | Each import gets its own store and its own random streams. Do not copy-paste nodes. |
| A lever the user will vary | `declare` (Pro), or a named `Constant` | Everything the what-if questions touch |
| A rule that lives outside SpiceGrinder (an existing pricing service) | `ServiceCall` (Pro) | The address must be on the operator's allow-list; not in the golden-output gate, so say it needs the service running |
| A slow random quantity on a fast step (a daily weather draw held over 24 hourly rows, a regime that changes at midnight) | A `Recur` that refreshes its state only when the step counter says so: `if(mod(h, 24) == 0, new draw, s[k])`, with the draws in its input | Per-node streams fix the draw order; check that the held value changes only at the boundary |
| A continuous profile by time of day or season (solar, temperature, a load shape) | `Profile` (one node: the value of a `time:value` profile at each step, step or linear, repeating, with a second profile for a year shape, `scale` and `offset`), times a random level in a `Calculate` when the level is random; `interp(x, x0,y0, x1,y1, ...)` and `lookup(...)` read a table from a clock column; `RateSchedule` is for event counts only | State the shape and its source as an assumption |
| Stock that expires (perishable goods, batches with a shelf life) | One `Recur` with one state cell per remaining-life class; sell the oldest first, shift the cells each step, and report what falls off the end as expired | Check units in = units sold + expired + on hand; a shelf life that is a lever must not exceed the number of cells (a declare has no range check) |
| Orders or shipments in flight with variable lead times | State cells indexed by arrival step (one cell per possible delay), written when the order is placed and read when the step reaches it | Several orders can be in flight; decide whether the reorder trigger counts them (inventory position) or only on-hand stock, since that choice can change the result more than the levers |
| A count among N individuals where N (or the probability) is state (survivors, defects, arrivals in a step), or any draw whose parameters follow the model (a seasonal mean) | `Draw distribution="Binomial" params="n = x[0]; p = x[1]"` over the input columns (any scalar distribution of the library; `lambda = ...`, `mean = ..., sigma = ...`); a Normal approximation is wrong at small N, where extinction and stockouts happen | A standard `Binomial` costs one uniform per trial, so a very large N is slow; say which approximation you used if you used one. `Draw` takes its state from its input, so a state read from `SharedState` is one row behind, and a `Recur` cannot feed it in the same row |
| A probability of an event (extinction, stockout, ruin) | One run with many independent paths: `resetEvery` on the `Recur` that holds the state, a latched flag column set when the event happens, and `50 x R` rows for R replications; report the fraction of paths with the flag set with a Wilson interval | A rare event needs many paths: size R from the interval width you need, and say how many you ran |
| A stock with a capacity and limited flow in and out (battery, tank, buffer, cash with an overdraft limit) | One `Recur` whose state is the stored amount, so the response lands in the same step; clamp the state to its bounds | Check conservation, the bounds and the extremes; clamp floating-point drift |
| Seasonal or time-of-day rates | A time-step model: `RateSchedule` (one node: the number of events per step from `time:rate` points, step or linear, optionally repeating, `scale` as the lever). A `ProcessFlow` model: its `rate` option (the same points; the `arrival` input becomes an `Exponential` of rate 1) | Exact: the mean of each step is the integral of the rate. Check arrivals per hour against the integral. |
| Threshold controller with a delay (autoscaling, thermostat, smoothed reorder) | One `Recur` combining a moving-window reaction rule, orders-in-flight state cells (or pending order + time left), and a clamped stock/capacity | Keep cooldown and whether the delay applies to removals as levers. Pair with `Profile` (or `interp`) for daily load curves. |
| Time-weighted averages (queue length over event time) | A `Recur` with area, previous time, previous value as state | Event rows are unevenly spaced, so the mean over rows is wrong: a queue length that lasts a long time and one that lasts an instant each count once. Weight each value by how long it lasted: the sum of value x (next time - this time), divided by the total time. State columns: the running area, the previous time, the previous value. |

## ProcessFlow in short

A Pro filter that runs an event calendar inside one node. Stations are `Name:servers` pairs, `entry` says where arrivals go, `routing` is `From>To:prob` edges with `exit` as the way out. The arrival gap and each station's service time are ordinary input nodes with roles (`arrival`, `service.<Station>`), so any distribution, `Empirical` table or fitted model can drive it. Arrivals that vary with the clock use the `rate` option (`time:rate` points, step or linear, optionally repeating); the arrival input is then an `Exponential` of rate 1 for a Poisson stream. `output="events"` (default) gives one row per event (time, entity, station, type, queue, busy, in-system); `output="entities"` gives one row per departed customer (exit time, entity, time in system, total wait, total service, visits), which is what most per-customer questions need. Time is dimensionless. Confirm attribute names against the catalog entry.

Use it when the system is a queueing network: arrivals, stations with a number of identical servers each, FIFO, and probabilistic routing. Model it like this:
- one `ProcessFlow`, one station per physical stage, `servers` from the real count; the number of servers is a lever (`declare`);
- the arrival input is a gap distribution (an `Exponential` for a Poisson stream, or fitted); the service inputs are distributions per station;
- customers who choose among several lanes by queue length: a station group, `stations="Lane[${lanes}]:1"` with `entry="Lane"` (or `Shop>Lane:1`); each lane has its own queue and the customer joins the one with the fewest present when it joins (`ties="first"` makes the lowest lane busiest: a modeling choice to state; `ties="random"` spreads them). One station with that many servers is one shared line, a different (shorter-wait) system; random lane choice is far worse (3 lanes at 80% load: 1.28 minutes joining the shortest against 1.08 shared and 4.0 random);
- a service time that grows with an attribute (checkout time by basket, shopping time by items): `serviceScale="Lane: 0.9 + 0.1 * items"` multiplies the service input's draw (give the input a Gamma or Exponential factor of mean 1) by an expression of the attribute names; use `serviceBy` instead when each value of a category has its own distribution;
- a service time that is a planned or scheduled time plus a random extra (a turnaround that is the later of the minimum turn and the schedule, plus a delay), or a plan plus noise centered on 0: `serviceTime="Turn: max(mint, sdep - time) + draw"` makes the expression the whole service time and `draw` the service input's draw, which may be negative there (the result must be at least 0, so write `max(0, ...)` around a noise term); do not add a second station for the extra. A `serviceTime` that does not name `draw` needs no service input;
- a stage where nobody waits (shopping before checkout, a transit, a cooking time) is a delay station, `Name:inf`; entities leave it in the order their delays end, which also re-orders them for the stations after it;
- loops back (rework, readmission) are edges in `routing`;
- measure per-customer waits from `output="entities"`; measure utilization and queue length over time from the event log with the time-weighted recipe.

**More features: read `references/processflow-features.md` only for the lines you need** (indexed at the top of that file).

`ProcessFlow` does **not** have, and the skill must not fake:
- preemption (a more urgent arrival interrupting a service in progress), or any discipline other than first come first served and priority by an expression of the entity and its wait;
- preemption of a held resource by a higher priority (`contend` only decides who gets units that come free); a service time that depends on how late an entity is against a schedule *and* on state the clock does not give (`serviceScale` sees the attributes, the queue state and `time`); a feedback rule that reads the queue or the utilization (a controller: a `schedule` follows the clock only);
- escalation during a service other than cutting it off (`overruns` ends the service and sends the claim on; a `timeouts` entry, by wait or by `age`, applies only while the claim waits in that queue), and sending a claim back anywhere but the station it last left by a timeout (`back`; for any other return route, use attributes and conditional routing, or one escalation station per origin);
- crowd-dependent route choice on a network of lines, timetables, express or short-turn service: a `network` has static routes and trains that run its whole cycle. Journey times, routes, changes, train loads, riders left behind and bunching are `network` and `transit`, with no script. Say so;
- a stock that decreases over time (spoilage, leakage), shared by several stations, or refilled by a size that depends on the level; a lost transaction that returns its stock; jockeying (switching lines);
- changing a drawn attribute during the stay (only declared `state` attributes change via `sets`), or guards that read a queue length;
- batch arrivals (closed networks, a fixed population circulating, are `initial` with no arrival input: see `references/processflow-features.md`);
- continuous-state flows (those are `Recur` approximations).

When the system needs one of these, the options are, in order: (1) restate the question so the mechanism does not matter, and say so; (2) approximate with the nearest supported structure and state the direction and rough size of the bias (priority classes as separate `ProcessFlow`s over split capacity, for example, which is *not* the same system); (3) use `Recur` on a customer row for a hand-built rule when the line is still first come first served (a two-server shared line is in `Recur-Patterns.md`; a customer row cannot express priority, because customers then start service in a different order from the one they arrived in), or the time-step slot model in `references/slot-models.md` when it is not; (4) `extend-spicegrinder` for a custom component; (5) say that this part is outside what SpiceGrinder simulates.

## Feedback and the one-row delay

All feedback through `SharedState` is delayed by one row, by design: results do not depend on where nodes sit in the model. Decide for every loop whether one row of delay is a faithful stand-in for the real delay:
- If one row is the real delay (the reorder rule sees yesterday's stock), fine, and say so.
- If the real response is immediate within the step, keep both sides inside one `Recur` or `Calculate`.
- If the real delay is longer, add the delay as a pipeline of cells (the lead time of an order) and state its length.
- If shortening the step would change the answer, the loop is sensitive to the delay; say so in the report.

## Typical systems and their shape

| System | Row | Shape |
|---|---|---|
| Inventory, one item | day | `Recur` for stock with a reorder rule, or `SharedState` when other parts read the stock. Demand `NegativeBinomial`. Lost sales or backorders is an interview question. |
| Several stores and a warehouse | day | One store library, `Import`ed per store, a shared warehouse store, an allocation rule when stock is short (`samples/pro/inventory-warehouse.xml`). |
| Price that reacts to stock, demand that reacts to price | day | Two loops through `SharedState`, a smoothed stock, a bounded price (`samples/pro/inventory-price-feedback.xml`). |
| Cash runway / financial balance | month | `Recur`, with regimes by `Markov`; first-ruin as a measure (`samples/simulation/cash-runway-*`). |
| Support desk / one queue | customer | `Recur` with Lindley (`recur-lindley-queue.xml`), or `ProcessFlow` with one station. |
| Clinic / call center / checkout with several stations, first come first served | event or entity | `ProcessFlow`. |
| Emergency department with triage priority and class-dependent treatment | event or entity | `ProcessFlow` with `attributes`, `priority` and `serviceBy`. A treatment that needs a room AND a physician: `resources`, `needs`, and `keeps`/`releases` when the room is held longer than the physician. Each pool's utilization comes from the free-unit columns. |
| Bike share, car share, returnable containers: units of stock that move between places with their users | event | `ProcessFlow` with the **units as entities**: each place is a single-server station holding its units in the queue, the service is the wait for the next user (an `Exponential` of rate 1 with `serviceScale` = 1 / the pickup rate; for a rate that follows the clock, an `overruns` entry such as `Dock: elapsed > 30 > Dock` cuts and redraws it), the destination is a `state` attribute set at pickup and read by routing (`Ride>Dock[dest]:1`), a full place is `queueLimit` to a short ride on to another. A pool cannot model this (a unit cannot leave one pool and join another). Not possible: a truck or rider that goes where stock is high or low (no expression reads another station's queue), and demand lost at an empty place (riders are not entities). |
| Wafer fab or job shop with re-entrant routes (a lot visits the same tool groups many times) | event or entity | `ProcessFlow` with a `state` step counter `g`: `sets="Move: g = g + 1, tg = choose(g, ...)"` and routing `Move>T[tg]:1` to a group with one member per tool group (`T[106]:10,9,21,...`); process times are one `serviceTime` table indexed by `g`. Batches of one product and step: one batch station per step, each with `needs` on the tool group's pool, so the tools are shared and batches never mix. Calendar PMs staggered across a group's tools: a capacity `schedule` (one tool down at a time, evenly spread; `poolSchedule` for pooled tools), with random failures in `breakdowns`. Not possible: sequence-dependent setups and setup-aware dispatching (a server does not remember what it ran), wafer-counter PMs, breakdowns of a pool, and dispatching that keeps a tool for an expected lot or needs the same tool as an earlier step. Say what each leaves out: they all add waiting. |
| The same, when an urgent arrival may interrupt (preempt) a treatment already in progress | step (a minute, say) | Slot model on `SharedState` with `Calculate` nodes and `let`; see `references/slot-models.md`. |
| Machine reliability | step | `Markov` for state, or `Weibull` time to failure with `Recur`. |
| Epidemic / adoption / population | step | `Recur` with coupled state columns. Fixed-step approximation; state the step. |
