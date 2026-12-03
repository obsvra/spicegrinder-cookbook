# Event-log recipes: per-entity measures from a `ProcessFlow` event log

`experiment` reduces rows of one run to numbers (`mean(c3)`, `quantile(wait, 0.9)`, `--by station`). It cannot pair two rows of one entity, so a measure such as "the wait from arrival to the first service" or "who left without being seen" needs the event log reduced to one row per entity first. Models fitted to real data nearly always need it, and it is short. If the measure you need is the entity's **total** wait, service or time in the system, do not reduce anything: use `output="entities"` (one row per departed entity, with `sojourn`, `wait`, `service`) and give `experiment` the names with `columns="..."` on the dataset.

## Columns and event types

An event log (`output="events"`, the default) has one row per event: `time, entity, station, type, queue, busy, inSystem`, then the entity's attributes in the order of `attributes`, then any state attributes, then pool columns and `servers`. Without a `columns` attribute on the dataset the header says `dim0, dim1, ...`, so name the first seven yourself. Event types: 0 arrive, 1 start, 2 finish, 3 exit, 7 capacity step, 10 timeout (gave up), 11 balk (queue full). `station` is the 0-based position in `stations`. Do not assume the numbers: print `stations` and read them off.

## Wait to the first service, by class and by arrival hour

```python
import pandas as pd
cols = ['time', 'entity', 'station', 'type', 'queue', 'busy', 'inSystem']
ev = pd.read_csv('events.csv')                       # grind --header ... --out events.csv
ev.columns = cols + list(ev.columns[len(cols):])
ARRIVE, START, FINISH, EXIT, TIMEOUT = 0, 1, 2, 3, 10
SERVICE_STATIONS = {1}                               # the stations where "seen by a provider" starts

arrived = ev[ev.type == ARRIVE].groupby('entity').time.first()
started = ev[(ev.type == START) & ev.station.isin(SERVICE_STATIONS)].groupby('entity').time.first()
gave_up = ev[ev.type == TIMEOUT].groupby('entity').time.first()

wait = (started - arrived).dropna()                  # minutes (or whatever the clock unit is) to the first start
warm = 2 * 1440                                      # drop the warm-up: keep entities that arrived after it
wait = wait[arrived.reindex(wait.index) >= warm]
hour = ((arrived % 1440) // 60).reindex(wait.index)  # clock unit minutes, day 1440
print(wait.mean(), wait.quantile([.5, .9]).tolist(), wait.groupby(hour).mean().round(1).to_dict())
```

Per class: join the attribute column (`ev.groupby('entity')[['acuity']].first()`) to `wait`. The waiting time includes waiting for a resource unit when the station `needs` a pool.

## Left without being served

An entity that timed out (type 10) or balked (type 11) never has a start at the service stations. Count them among the entities that arrived after the warm-up: `share = arrived_after_warmup.index.isin(gave_up.index).mean()`. Entities with no `exit` row and no timeout at the end of the run are still inside; either drop the entities that arrived in the last stretch of the horizon, or use `output="entities"` with `censored="true"` to get a row for each of them.

## Time in the system

`exit - arrived` is the time from the first arrive row to the exit row. If an entity keeps a resource or a station after it has really left (an admitted patient's inpatient stay after boarding, say), the exit row comes after the stay: end the measure at the start row of the station that marks leaving, as you would for the wait.

## Several seeds

Run the seeds in parallel and reduce each log on its own; then report the mean of the per-seed values with the spread across seeds, not one pooled number:

```bash
seq 1 20 | xargs -P 4 -I{} java -cp spicegrinder.jar com.obsvra.spicegrinder.tools.Grind --quiet --seed {} --count 100000000 --header --out runs/s{}.csv model.xml
```

A large `--count` is fine: a `ProcessFlow` with `until` or `closes` ends itself. Use `experiment` for everything that is a measure of rows (utilization with `twmean`, per-station queues with `--by station`, lever grids with `--baseline`), and this reduction only for the entity-level measures it cannot do.
