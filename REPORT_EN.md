# Does Loosening the Pair-Similarity Threshold Buy Novelty?
## A Controlled Ablation of SIM_MIN_BAND in a Cross-Disciplinary Hypothesis Discovery Engine

**Veronica Fuze · discovery-neuro-ml · November–December 2026**

---

## 1. Motivation

A local, fully reproducible pipeline generates cross-disciplinary research hypotheses from daily arXiv feeds: papers are fetched, embedded, paired by embedding similarity (bounded by a threshold `SIM_MIN_BAND`), and a locally hosted LLM (Qwen via Ollama) generates a hypothesis bridging each pair. A quality gate scores every hypothesis on five components: LLM reasoning, hard constraints, novelty, cross-disciplinarity, cliche penalty.

The intuitive assumption behind distance-based discovery is that **farther pairs should yield more novel bridges**. This report tests that assumption directly: we ran the same pipeline with the threshold at 0.40 (five runs + one control) and lowered it to 0.35 (two runs), asking whether more distant pairs increase mean novelty.

## 2. Method

- **Pipeline:** arXiv fetch → embeddings → pair selection (`SIM_MIN_BAND`) → hypothesis generation (local Qwen) → quality gate.
- **Pre-registered criterion:** a configuration is considered successful if **mean novelty ≥ 2.7** while mean total score stays ≥ ~3.5.
- **Safeguards against void:** (1) a used-pair registry prevents re-proposing the same bridge across runs; (2) pair over-selection guards against empty candidate pools.
- **Design:** 5 runs at threshold 0.40 (Mon–Thu), 2 probe runs at 0.35 (Sat, Mon), 1 control run back at 0.40 (Wed) to verify that the baseline reproduces after the week and rule out corpus drift.

## 3. Results

![Curve](report_curve_en.png)

| Run | Date | Threshold | Hyp. | Mean score | Max | Score ≥ 4.0 | Mean novelty | Median novelty | Mean similarity |
|-----|------|-----------|------|-----------|-----|-------------|--------------|----------------|-----------------|
| R1 | Nov 26 | 0.40 | 15 | 3.99 | 4.55 | 7 | 2.80 | 3.0 | 0.436 |
| R2 | Nov 27 | 0.40 | 15 | 3.91 | 4.17 | 4 | 2.90 | 3.0 | 0.384 |
| R3 | Nov 30 | 0.40 | 15 | 3.88 | 4.55 | 6 | 3.07 | 3.0 | 0.499 |
| R4 | Dec 01 | 0.40 | 15 | 4.04 | 4.92 | 10 | 3.07 | 3.0 | 0.490 |
| R5 | Dec 03 | 0.40 | 15 | 3.74 | 4.23 | 1 | 2.73 | 3.0 | 0.464 |
| P1 | Dec 05 | 0.35 | 15 | 3.84 | 4.23 | 6 | 2.67 | 3.0 | 0.421 |
| P2 | Dec 07 | 0.35 | 13 | 3.90 | 4.33 | 5 | 2.54 | 2.0 | 0.410 |
| CTRL | Dec 09 | 0.40 | 15 | 4.02 | **5.00** | 6 | **3.00** | 3.0 | 0.487 |

## 4. Main conclusion

**Lowering the pair-similarity threshold from 0.40 to 0.35 does not increase mean novelty while quality holds; both probe runs fell below the pre-registered corridor (2.67 and 2.54 vs 2.7–3.1), and the control run back at 0.40 restored it (3.00).**

On average, farther pairs do not buy novelty — **they buy variance**. The result contradicts the naive "distance ⇒ novelty" intuition for this pipeline.

## 5. Secondary observations

1. **Variance, not mean.** At 0.35 the median stayed at 3.0 in P1 but dropped to 2.0 in P2; the mean was dragged by one novelty-1.0 outlier in P1 and seven novelty-2.0 hypotheses in P2. Loosening the threshold produces a heavier low tail rather than a higher center.
2. **Two mechanisms of brilliance.** The first perfect-score hypothesis of the project (5.00: DIVA → DepM³, multimodal depression detection, novelty 4.0, sim 0.547) came from the *closest* pair of its run, while the highest-novelty hypothesis earlier (4.0: grounding consciousness → emergent symbols, sim 0.387) came from the *far* end. Close pairs with solid common ground and far pairs with exotic bridges appear to shine through different mechanisms — a promising fork for future analysis.
3. **The cross component is corpus-sensitive.** In R5 the mean cross-disciplinarity dropped to ~3.0 (vs 5.0 in other runs) with `hard` mostly at 2 — plausibly a flatter pair composition from a double daily feed. The gate's components are not equally stable across corpus composition.
4. **Pipeline robustness.** Zero failures across 8 runs after the fetch-throttling fix; the only incident was a transient arXiv 403 on one day.

## 6. Standout hypotheses

- **DIVA → DepM³ (5.00, sim 0.547, CTRL).** Disentangling stable participant-specific representations to make multimodal depression detection more reliable and interpretable.
- **Grounding consciousness → Emergent symbols (4.12, novelty 4.0, sim 0.387, P1).** Applying the self-diagnosis process of the Dynamical Emergence Theory to improve LLM identification of emergent symbols.
- **Biomorphic spiking control → Reservoir computing (4.30, sim 0.369, P2).** Antiphase synchronization control for stabilizing reservoir dynamics at linear-regression cost.

## 7. Limitations

- Only **two** data points at 0.35; the 0.35–0.40 interval was not mapped, and the conclusion is about the effect's *direction* and practical magnitude, not a fine-grained response curve.
- Novelty is an **LLM-proxy score**, not an external ground truth (no citation/recency audit).
- Single source (arXiv cs/physics/neuro feeds), single LLM, single embedding model; results may not transfer to other corpora or models.
- Run-to-run corpus drift is real (R5 vs R4 differ by 0.31 in mean novelty at the same threshold); the control run mitigates but does not eliminate this.

## Appendix A. Timeline

- Nov 26 – Dec 03: five daily runs at 0.40 (R1–R5), corridor 2.73–3.07 established.
- Dec 04: arXiv returned 403; pipeline idled, no changes.
- Dec 05: first probe run at 0.35 (P1: 2.67).
- Dec 07: second probe run at 0.35 (P2: 2.54).
- Dec 09: control run at 0.40 (CTRL: 3.00) — conclusion locked.

## Appendix B. Artifacts

- Repo: `github.com/veronikafuze/discovery-neuro-ml`
- Per-run archives: `archive/<date>_<band>_<run>` (CSV, report, figures, config snapshot in git history)
- This report: `REPORT_EN.md` (public), `REPORT_RU.md` (internal)
