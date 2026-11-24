import quality_gate as qg

HYP = """HYPOTHESIS: If we apply contrastive alignment of retinal ganglion cell
responses from Paper A to the training of EEG encoders in Paper B, we can
improve cross-subject generalization of visual decoding.
RATIONALE: Both works rely on mapping neural signals into a shared embedding space.
HOW TO TEST: Compare top-1 accuracy on the THINGS-EEG-2 benchmark with and without
the alignment loss; expect at least 5% improvement.
NOVELTY: Contrastive retinal alignment is missing in EEG encoder training."""

A1 = ("We study contrastive learning of retinal ganglion cell responses and show "
      "that alignment losses improve representation quality for downstream visual tasks.")
A2 = ("We propose a gallery-level alignment method for real-life vision decoding "
      "from EEG and evaluate on the THINGS-EEG-2 benchmark.")

if __name__ == "__main__":
    print("=== test_novelty ===")
    verdict = qg.evaluate(HYP, A1, A2)
    print()
    for k, v in verdict.items():
        print(f"{k}: {v}")
