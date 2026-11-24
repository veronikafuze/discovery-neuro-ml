# 2b_select_pairs.py — умный отбор пар между шагами 2 и 3.
# 1) исключает статьи из реестра used_papers.txt
# 2) берёт пары из «золотой середины» сходства (SIM_MIN_BAND..SIM_MAX_BAND)
# 3) не даёт одной статье занимать больше MAX_USES_PER_PAPER пар
# 4) при нехватке добирает лучшие пары из-за пределов диапазона
# Результат: output/pairs_selected.csv

import csv
import re
import os
import sys
from config import NUM_HYPOTHESES, SIM_MIN_BAND, SIM_MAX_BAND, MAX_USES_PER_PAPER

PAIRS_FILE = os.path.join("output", "pairs.csv")
OUT_FILE = os.path.join("output", "pairs_selected.csv")
USED_FILE = "used_papers.txt"

def norm_id(url: str) -> str:
    # нормализуем arXiv URL до ID без версии (v1/v2 не различаем)
    m = re.search(r"abs/(\d{4}\.\d{4,5})", url or "")
    return m.group(1) if m else (url or "")

def load_used() -> set:
    if not os.path.exists(USED_FILE):
        return set()
    with open(USED_FILE, encoding="utf-8") as f:
        return {norm_id(line.strip()) for line in f if line.strip()}

def pick(rows, used, lo, hi, budget, counts, taken):
    chosen = []
    for r in rows:
        if len(chosen) >= budget:
            break
        a = norm_id(r[URL_A]); b = norm_id(r[URL_B])
        if a == b or (min(a, b), max(a, b)) in taken:
            continue
        if a in used or b in used:
            continue
        if counts.get(a, 0) >= MAX_USES_PER_PAPER or counts.get(b, 0) >= MAX_USES_PER_PAPER:
            continue
        if not (lo <= float(r[SIM_COL]) <= hi):
            continue
        chosen.append(r)
        taken.add((min(a, b), max(a, b)))
        counts[a] = counts.get(a, 0) + 1
        counts[b] = counts.get(b, 0) + 1
    return chosen

def main():
    ignore_used = "--ignore-used" in sys.argv
    if not os.path.exists(PAIRS_FILE):
        print("Нет output/pairs.csv — сначала запустите 2_embed_and_find_pairs.py")
        return
    with open(PAIRS_FILE, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        rows = list(reader)
    if not rows:
        print("pairs.csv пуст — больше пар не найдено")
        return
    global SIM_COL, URL_A, URL_B
    SIM_COL = next(c for c in fieldnames if "similar" in c.lower())
    url_cols = [c for c in fieldnames if "url" in c.lower()]
    URL_A, URL_B = url_cols[0], url_cols[1]

    used = set() if ignore_used else load_used()
    if not ignore_used and used:
        before = len(rows)
        rows = [r for r in rows
                if norm_id(r[URL_A]) not in used and norm_id(r[URL_B]) not in used]
        print(f"Реестр used_papers.txt: исключено {before - len(rows)} пар со знакомыми статьями")

    rows.sort(key=lambda r: float(r[SIM_COL]), reverse=True)
    counts, taken = {}, set()
    in_band = pick(rows, used, SIM_MIN_BAND, SIM_MAX_BAND, NUM_HYPOTHESES, counts, taken)
    extra = []
    if len(in_band) < NUM_HYPOTHESES:
        extra = pick(rows, used, 0.0, SIM_MAX_BAND, NUM_HYPOTHESES - len(in_band), counts, taken)
    selected = in_band + extra
    print(f"В диапазоне {SIM_MIN_BAND}-{SIM_MAX_BAND}: {len(in_band)} пар, добрано из резерва: {len(extra)}")

    with open(OUT_FILE, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(selected)
    print(f"Готово: {OUT_FILE} — {len(selected)} пар для генерации")

if __name__ == "__main__":
    main()
