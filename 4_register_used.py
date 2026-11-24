# 4_register_used.py — после успешного прогона добавляет статьи из отчёта в реестр.
# Запускать ПОСЛЕ того, как вы посмотрели/использовали отчёт.

import csv
import re
import os

SRC = os.path.join("output", "hypotheses.csv")
DST = "used_papers.txt"

def norm_id(url: str) -> str:
    m = re.search(r"abs/(\d{4}\.\d{4,5})", url or "")
    return m.group(1) if m else (url or "")

def main():
    if not os.path.exists(SRC):
        print("Нет output/hypotheses.csv — нечего регистрировать")
        return
    with open(SRC, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    url_cols = [c for c in (rows[0].keys() if rows else []) if "url" in c.lower()]
    new_ids = set()
    for r in rows:
        for c in url_cols:
            i = norm_id(r.get(c, ""))
            if i:
                new_ids.add(i)
    existing = set()
    if os.path.exists(DST):
        with open(DST, encoding="utf-8") as f:
            existing = {norm_id(l.strip()) for l in f if l.strip()}
    add = sorted(new_ids - existing)
    with open(DST, "a", encoding="utf-8") as f:
        for i in add:
            f.write("http://arxiv.org/abs/" + i + "\n")
    print(f"Реестр обновлён: добавлено {len(add)} новых статей, всего {len(existing) + len(add)}")

if __name__ == "__main__":
    main()
