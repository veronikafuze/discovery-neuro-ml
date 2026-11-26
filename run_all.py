import subprocess
import sys
import os
os.environ.setdefault("HF_HUB_OFFLINE", "1")

STEPS = [
    "1_fetch_papers.py",
    "2_embed_and_find_pairs.py",
    "2b_select_pairs.py",
    "3_generate_hypotheses.py",
    "4_register_used.py",
    "quality_gate.py",
    "5_visual_report.py",
]

for step in STEPS:
    print(f"\n=== RUN: {step} ===", flush=True)
    r = subprocess.run([sys.executable, step])
    if r.returncode != 0:
        print(f"\n[run_all] STOPPED at {step}, exit code {r.returncode}", flush=True)
        sys.exit(r.returncode)

print("\n[run_all] ALL DONE — see output/hypotheses_report.md and output/visual_report.md", flush=True)
