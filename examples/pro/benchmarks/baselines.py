#!/usr/bin/env python3
"""Baseline scores for the four benchmarks with known truth (USE-5, D75).

Writes each benchmark with grind, then scores simple, standard methods against the truth columns, which the methods never see.
The numbers go in docs/Benchmarks.md. Anyone can rerun them:

    python3 baselines.py --grind "path/to/grind" [--out DIR]

`--grind` is the command that runs grind (the launcher, or "java -cp spicegrinder-pro.jar com.obsvra.spicegrinder.tools.Grind").
Needs numpy, pandas and scikit-learn.
"""
import argparse
import os
import shlex
import subprocess
import sys

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier, IsolationForest
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import average_precision_score

HERE = os.path.dirname(os.path.abspath(__file__))
MODELS = HERE
SIZES = {"anomaly-latency": 43200, "forecast-demand": 17520, "fraud-payments": 60000, "causal-uplift": 20000}


def grind(cmd, name, out):
    path = os.path.join(out, name + ".csv")
    args = shlex.split(cmd) + ["--count", str(SIZES[name]), "--header", "--quiet", "--out", path, os.path.join(MODELS, name + ".xml")]
    subprocess.run(args, check=True)
    return pd.read_csv(path)


def truthless(df):
    return df[[c for c in df.columns if not c.startswith("truth_")]]


# --- anomaly ---------------------------------------------------------------------------------------------------------------

def anomaly(df):
    train, test = df[df.minute < 14 * 1440], df[df.minute >= 14 * 1440]
    feats = ["requests", "p50_ms", "p95_ms", "errors", "cpu_pct"]
    share = 0.08  # roughly the share of minutes inside incidents: each method flags as many minutes
    rows = []

    # 1. p95 above a global threshold, set on the training days
    thr = np.quantile(train.p95_ms, 1 - share)
    rows.append(("p95 above a global threshold", test.p95_ms > thr))

    # 2. p95 against the same hour of day in training (a z-score per hour)
    hour = (train.minute // 60) % 24
    mu, sd = train.p95_ms.groupby(hour).mean(), train.p95_ms.groupby(hour).std()
    th = (test.minute // 60) % 24
    z = (test.p95_ms.values - mu.loc[th].values) / sd.loc[th].values
    rows.append(("p95 z-score by hour of day", z > np.quantile(z, 1 - share)))

    # 3. IsolationForest on all five metrics
    forest = IsolationForest(n_estimators=200, random_state=0).fit(truthless(train)[feats])
    s = -forest.score_samples(truthless(test)[feats])
    rows.append(("IsolationForest on the five metrics", s > np.quantile(s, 1 - share)))

    out = []
    for name, flag in rows:
        flag = np.asarray(flag)
        truth = test.truth_anomaly.values == 1
        tp = (flag & truth).sum()
        p, r = tp / max(1, flag.sum()), tp / max(1, truth.sum())
        f1 = 2 * p * r / max(1e-12, p + r)
        inc = test[test.truth_incident > 0].assign(flag=flag[test.truth_incident.values > 0])
        found = inc.groupby("truth_incident").flag.any()
        delays = [g.minute[g.flag].min() - g.minute.min() for _, g in inc.groupby("truth_incident") if g.flag.any()]
        by_kind = inc.groupby("truth_kind").flag.mean()
        out.append((name, p, r, f1, found.mean(), np.median(delays) if delays else float("nan"), by_kind))
    return out


# --- forecast --------------------------------------------------------------------------------------------------------------

def forecast(df):
    test = df[df.day >= 640]
    out = []
    # seasonal naive: the same hour one week before (for the whole horizon, the last week before the forecast is repeated)
    last = df[(df.day >= 633) & (df.day < 640)].orders.values
    naive = np.tile(last, int(np.ceil(len(test) / len(last))))[: len(test)]
    out.append(("seasonal naive (the last week, repeated)", naive))
    # the same with the trend and the shift taken out: mean of the last 4 weeks by hour of week
    recent = df[(df.day >= 612) & (df.day < 640)]
    prof = recent.groupby(recent.hour_index % 168).orders.mean()
    out.append(("mean of the last 4 weeks, by hour of week", prof.loc[test.hour_index % 168].values))
    res = []
    for name, f in out:
        res.append((name, np.abs(f - test.truth_mean.values).mean(), np.abs(f - test.orders.values).mean(),
                    np.abs(f - test.truth_mean.values)[test.truth_holiday.values != 1].mean()))
    floor = np.abs(test.truth_mean.values - test.orders.values).mean()
    return res, floor


# --- fraud -----------------------------------------------------------------------------------------------------------------

def fraud_features(df):
    x = pd.DataFrame({
        "log_amount": np.log1p(df.amount), "log_distance": np.log1p(df.distance_km), "log_card_age": np.log1p(df.card_age_days),
        "velocity": df.payments_last_hour, "new_device": df.new_device,
        "night": ((df.hour >= 0) & (df.hour < 6)).astype(int),
    })
    for c in range(6):
        x[f"cat{c}"] = (df.merchant_category == c).astype(int)
    return x


def fraud(df):
    train, test = df[df.day <= 20], df[df.day >= 21]
    xtr, xte = fraud_features(train), fraud_features(test)
    ytr, yte = train.truth_fraud.values, test.truth_fraud.values
    out = []
    for name, m in [("logistic regression", LogisticRegression(max_iter=2000, class_weight="balanced")),
                    ("gradient boosting (HistGradientBoosting)", HistGradientBoostingClassifier(random_state=0))]:
        m.fit(xtr, ytr)
        s = m.predict_proba(xte)[:, 1]
        k = int(round(0.005 * len(test)))
        top = np.argsort(-s)[:k]
        prec = yte[top].mean()
        rec = yte[top].sum() / yte.sum()
        by = test.iloc[top].truth_pattern.value_counts()
        allp = test.truth_pattern.value_counts()
        recall_by = {p: by.get(p, 0) / allp[p] for p in (1, 2, 3)}
        out.append((name, average_precision_score(yte, s), prec, rec, recall_by))
    return out, yte.mean()


# --- causal ----------------------------------------------------------------------------------------------------------------

def causal(df):
    t = df.treated.values == 1
    y = df.outcome.values
    x = pd.DataFrame({"age": df.age, "tenure": df.tenure_months, "log_spend": np.log(df.past_spend)})
    ate, att = df.truth_effect.mean(), df.truth_effect[t].mean()
    out = [("naive difference in means", y[t].mean() - y[~t].mean(), y[t].mean() - y[~t].mean(), None)]
    e = LogisticRegression(max_iter=2000).fit(x, t).predict_proba(x)[:, 1]
    ipw_ate = np.mean(t * y / e) - np.mean((~t) * y / (1 - e))
    w = e / (1 - e)
    ipw_att = y[t].mean() - np.sum(w[~t] * y[~t]) / np.sum(w[~t])
    out.append(("inverse propensity weighting (logistic propensity)", ipw_ate, ipw_att, None))
    xs = x.assign(spend=df.past_spend)
    m1, m0 = LinearRegression().fit(xs[t], y[t]), LinearRegression().fit(xs[~t], y[~t])
    tau = m1.predict(xs) - m0.predict(xs)
    pehe = np.sqrt(np.mean((tau - df.truth_effect.values) ** 2))
    out.append(("regression in each arm (T-learner, linear)", tau.mean(), tau[t].mean(), pehe))
    return out, ate, att


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grind", required=True)
    ap.add_argument("--out", default="benchmark-runs")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    print("## Anomaly detection (anomaly-latency.xml): test days 14 to 29, each method flags 8% of minutes\n")
    print("| Method | Precision | Recall | F1 | Incidents found | Median delay (min) | Found by kind: spike, slowdown, errors, leak |")
    print("|---|---|---|---|---|---|---|")
    for n, p, r, f1, found, delay, by in anomaly(grind(a.grind, "anomaly-latency", a.out)):
        kinds = ", ".join(f"{by.get(k, float('nan')):.2f}" for k in (1, 2, 3, 4))
        print(f"| {n} | {p:.2f} | {r:.2f} | {f1:.2f} | {found:.2f} | {delay:.0f} | {kinds} |")

    res, floor = forecast(grind(a.grind, "forecast-demand", a.out))
    print("\n## Forecasting (forecast-demand.xml): forecast days 640 to 729 from days 0 to 639\n")
    print("| Method | MAE against truth_mean | MAE against orders | MAE against truth_mean on the 2 holidays |")
    print("|---|---|---|---|")
    for n, m1, m2, m3 in res:
        print(f"| {n} | {m1:.2f} | {m2:.2f} | {m3:.2f} |")
    print(f"| the truth itself (truth_mean as the forecast): the Poisson noise no method can remove | 0 | {floor:.2f} | 0 |")

    res, prev = fraud(grind(a.grind, "fraud-payments", a.out))
    print(f"\n## Fraud (fraud-payments.xml): train days 0 to 20, test days 21 to 29 (prevalence {prev:.2%})\n")
    print("| Method | PR-AUC | Precision at a 0.5% alert rate | Recall at 0.5% | Recall by pattern: testing, takeover, stolen |")
    print("|---|---|---|---|---|")
    for n, ap_, p, r, by in res:
        print(f"| {n} | {ap_:.3f} | {p:.2f} | {r:.2f} | {by[1]:.2f}, {by[2]:.2f}, {by[3]:.2f} |")

    res, ate, att = causal(grind(a.grind, "causal-uplift", a.out))
    print(f"\n## Causal inference (causal-uplift.xml): true ATE {ate:.2f}, true ATT {att:.2f}\n")
    print("| Method | Estimated ATE | Estimated ATT | PEHE (per-customer error) |")
    print("|---|---|---|---|")
    for n, e1, e2, pehe in res:
        print(f"| {n} | {e1:.2f} | {e2:.2f} | {'–' if pehe is None else f'{pehe:.2f}'} |")


if __name__ == "__main__":
    sys.exit(main())
