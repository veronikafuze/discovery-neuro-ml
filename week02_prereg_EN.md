# Week 02 Preregistration — Temperature Knob
**Intersected Papers / repo: discovery-neuro-ml**
Written and committed **before** the first run of the week. No peeking.

## Question of the week
Week 01 verdict: `SIM_MIN_BAND = 0.40` is optimal, and the winning driver was
**variance, not novelty** (more candidates survived the gate, not better ones).
This week we turn the second obvious knob: **generator temperature**.
If variance drives acceptance, higher temperature should look better too —
or break coherence first. Which wins?

## Frozen (unchanged from Week 01)
| Parameter | Value |
|---|---|
| Judge (`my-llama`) temperature | **0.3** (unchanged; scoring stays reproducible) |
| Judge options | num_predict 200, num_ctx 2048 |
| Retry structure | 2 attempts per pair, base T and T + 0.2 |
| EARLY_EXIT_TOTAL | 3.8 (passed threshold 3.0) |
| Gate weights | llm 0.30 / hard 0.20 / (novelty+1) 0.30 / cross 0.20 |
| Cliche penalty | 0.4 |
| Pair band | SIM_MIN_BAND 0.40 / SIM_MAX_BAND 0.63 |
| Papers per category | 150 (q-bio.NC x cs.LG x cs.NE) |
| Hypotheses budget per run | NUM_HYPOTHESES = 15 |
| Novelty measurement | MiniLM embeddings vs corpus, thresholds 0.35/0.45/0.55/0.65; excludes source pair abstracts |
| Embedding cache | output/paper_embeddings.npy (reused) |

Note: novelty is measured via embeddings only — it is **independent of
generator temperature**. Only generation changes; measurement stays clean.

## The knob
`GENERATOR_TEMPERATURE` in `config.py` (new). Retry attempt uses
`GENERATOR_TEMPERATURE + TEMP_RETRY_DELTA` with `TEMP_RETRY_DELTA = 0.2`.
At T = 0.7 this reproduces Week 01 exactly (attempts at 0.7 then 0.9):
**T = 0.7 is the control run.**

## Run grid (6 runs, ~0.5 day each)
| # | T (base / retry) | Role | Planned day |
|---|---|---|---|
| 1 | 0.2 / 0.4 | cold edge | Thu Dec 10 |
| 2 | 0.4 / 0.6 | low | Fri Dec 11 |
| 3 | **0.7 / 0.9** | **control — reproduces Week 01** | Sat Dec 12 |
| 4 | 1.0 / 1.2 | hot | Sun Dec 13 |
| 5 | 1.2 / 1.4 | hottest edge | Mon Dec 14 |
| 6 | 0.7 / 0.9 | control repeat — engine stability | Tue Dec 15 |

## Predictions (written before run 1)
1. **Coherence threshold:** at T >= 1.0 the fraction of pairs passing the
   gate drops sharply. We declare the coherence break point wherever
   pass-rate falls below 40% of the control run's pass-rate.
2. **Novelty:** the embedding-novelty score of surviving hypotheses will
   NOT rise with temperature (Week 01 lesson: variance, not novelty).
   If mean novelty of passed hypotheses increases with T, we were wrong
   about the mechanism.
3. **Corridor:** the control runs (3 and 6) are expected to land in the
   Week 01 corridor: leader total 2.7–3.1, mean total ~3.0 (Week 01:
   avg 3.73 run of 2026-11-25, avg 3.69 run of 2026-11-26).
4. If T = 1.0 outperforms the control on leader total AND keeps pass-rate
   within the corridor — the Week 01 conclusion generalizes: variance is
   the driver, and the engine was under-sampling.

## Stop rule
- A run that crashes is a data point: we record the failure rate and move on.
  No reruns, no parameter tweaks mid-week.
- If after run 4 the trend is already unambiguous (both edges clearly worse
  than control), runs 5–6 still proceed as planned — the grid is frozen.
- We do NOT add a 7th run "because it got interesting". That is Week 03's job.

## Logging
Each run records: T, retry T, pass rate, mean/leader total, mean novelty,
crashes. Comparison chart: pass-rate and leader total vs T, control marked.
