---
name: model-monitoring
description: Design or troubleshoot deployed model monitoring, including serving quality, drift and delayed labels.
---

# Model Monitoring

Labels arrive late or never; drift is the early-warning system, and feature
pipeline quality is where most "model" incidents actually start. Monitor the
inputs hardest.

## The Four Layers

| Layer | Question | Signals | Latency |
|-------|----------|---------|---------|
| Operational | Is it serving? | error rate, p99 latency, throughput, null-prediction rate | seconds |
| Feature quality | Are inputs sane? | null rates, out-of-range, missing entities, feature freshness, train/serve schema match | minutes |
| Drift | Does today look like training? | PSI/KS per feature, prediction distribution shift | hours–days |
| Performance | Is it still right? | task metric on matured labels; proxy metrics meanwhile | days–weeks |

Most teams build 3 before 2. Backwards: a broken feature join degrades the
model *today* and is *fixable today* — drift tells you to investigate,
feature quality tells you what broke.

## Choose monitoring signals

Use approved, privacy-preserving serving telemetry. Record model and feature versions, timestamps, score distributions and quality counters at the granularity the service permits. When delayed labels require a join, use an approved pseudonymous identifier or an existing evaluation pipeline. Avoid raw payloads, sensitive values and unnecessary identifiers. Define access and retention with the service owner. Use aggregates or suitably redacted samples where possible. Document blind spots if a signal cannot be collected.

## Drift That Doesn't Cry Wolf

PSI per feature, serving window vs training reference:

```python
def psi(expected: pl.Series, actual: pl.Series, bins: int = 10) -> float:
    cuts = expected.qcut(bins, include_breaks=True)  # bins from REFERENCE quantiles
    e = expected.cut(cuts).value_counts(normalize=True)
    a = actual.cut(cuts).value_counts(normalize=True)  # aligned, ε-smoothed
    return float(((a - e) * (a / e).log()).sum())
```

Conventional read: <0.1 stable, 0.1–0.25 investigate, >0.25 significant.
Treat as defaults to tune per feature, not laws.

- Reference = **training distribution**, fixed until retrain. A rolling
  reference adapts to gradual drift and never fires.
- Comparison window matches traffic seasonality (week vs week, not Tuesday
  vs training).
- Rank alerts by drift × feature importance — PSI 0.3 on the top feature is
  a page; on feature #47 it's a note.
- Prediction-distribution drift is the single best aggregate signal: cheap,
  label-free, and it summarizes all input drift the model actually responds
  to.

## Performance With Late Labels

- Join predictions to labels **by prediction time** as labels mature; a
  "last 30 days accuracy" metric silently measures only old traffic.
- Define per model: label maturity (when is a label final?), proxy metrics
  until then (click-through, downstream acceptance, human-override rate),
  and the correlation you've checked between proxy and true metric.
- Slice everything: overall metrics hide a collapsed segment (one region,
  one product line, new users). Alert on worst-slice, not just mean.
- Compare against the deployed baseline *and* a dumb baseline — a model
  drifting toward "predict the majority class" can look stable on accuracy.

## Retraining Triggers

Retraining is the response to *diagnosed* drift, not to any red number:

1. Alert fires → check feature quality first (most "drift" is a broken join
   or a stale feature — fix the pipeline, don't retrain on corrupt data).
2. Genuine world-change → retrain on recent data, evaluate on the *newest*
   matured slice (not a random split — that hides recency problems).
3. New model must beat deployed on the current-window eval before promotion;
   shadow or canary if the stakes justify it.
4. Log the trigger → action → outcome. A retrain that didn't recover the
   metric is a finding, not a checkbox.

## Rules

- Check telemetry coverage and the reliability of delayed label joins first.
- Feature quality checks (nulls, ranges, freshness, schema vs training) are
  tier one — most model incidents are data incidents wearing a costume.
- Drift reference is the training distribution, fixed; rolling references
  self-blind.
- Monitor prediction and feature drift. Calibrate alert thresholds to historical variability, missed incidents and false-alarm costs.
- Performance joins labels by prediction time and reports by slice, with
  worst-slice alerting.
- Every alert carries its first diagnostic action ("check feature X null
  rate in serving logs"), or it will be ignored by week three.
- Never retrain as a reflex; diagnose whether the pipeline broke or the
  world changed.
- Silence is a failure mode: alert on the monitoring jobs *not running*,
  and on the score-logging volume dropping — a dead monitor looks exactly
  like a healthy model.
