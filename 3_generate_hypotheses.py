import pandas as pd
import requests
import os
from config import (NUM_HYPOTHESES, OLLAMA_URL, OLLAMA_MODEL,
                    GENERATOR_TEMPERATURE, TEMP_RETRY_DELTA)
from quality_gate import evaluate

os.makedirs("output", exist_ok=True)

# Если попытка набрала total >= EARLY_EXIT_TOTAL — попытки 2 и 3 для этой
# пары пропускаются. Каждый пропущенный круг экономит ~4 минуты
# (генерация + оценка моделью). Порог сознательно выше проходного 3.0:
# добор до 3.1-3.7 редко улучшает гипотезу, но всегда стоит время.
EARLY_EXIT_TOTAL = 3.8

PROMPT_TEMPLATE = """You are a scientific futurist working at the intersection of disciplines.
You are given two papers from DIFFERENT fields. Find a non-obvious yet logical connection between them and formulate ONE testable research hypothesis.

Paper A:
Title: {title_a}
Abstract: {abstract_a}

Paper B:
Title: {title_b}
Abstract: {abstract_b}

STYLE RULES:
- In the NOVELTY section, do NOT start with template phrases like
  "This connection may be non-obvious to specialists from both fields".
  Instead, state concretely which specific capability, method or finding
  from one paper is missing in the context of the other, and why this
  combination has not been made before.
- Do not invent facts about the papers. Every claim about Paper A or
  Paper B must be supported by their abstracts above.

Answer strictly in the following format (no markdown, no introductions):

HYPOTHESIS: <one sentence — what if we apply X from paper A to problem Y from paper B>

RATIONALE: <2-3 sentences on why this could work — what shared structure/principle exists in both works>

HOW TO TEST: <1-2 concrete experiments or metrics to verify the hypothesis>

NOVELTY: <1 sentence — which specific capability, method or finding from one paper is missing in the other's context>
"""

def call_ollama(prompt: str, temperature: float = 0.7) -> str:
    try:
        r = requests.post(OLLAMA_URL, json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": temperature,
                        "num_predict": 500,
                        "num_ctx": 2048},
        }, timeout=900)
        r.raise_for_status()
        return r.json().get("response", "").strip()
    except Exception as e:
        return f"[Ollama ERROR: {e}]"

def build_prompt(row) -> str:
    return PROMPT_TEMPLATE.format(
        title_a=row["paper_a_title"],
        abstract_a=row["paper_a_abstract"][:500],
        title_b=row["paper_b_title"],
        abstract_b=row["paper_b_abstract"][:500],
    )

if __name__ == "__main__":
    print("=== Step 3: Generating hypotheses with the local Ollama model ===")
    pairs_df = pd.read_csv("output/pairs_selected.csv")
    pairs_df = pairs_df.head(NUM_HYPOTHESES)

    results = []
    for i, row in pairs_df.iterrows():
        print(f"\n[{i+1}/{len(pairs_df)}] similarity={row['similarity']}")

        prompt = build_prompt(row)
        best = None  # (total, hypothesis, verdict)

        # --- до 3 попыток генерации с разной температурой ---
        for attempt, temp in enumerate(
                [GENERATOR_TEMPERATURE, GENERATOR_TEMPERATURE + TEMP_RETRY_DELTA],
                start=1):
            print(f"  ⏳ Attempt {attempt}/2 (temperature={temp})...")
            answer = call_ollama(prompt, temperature=temp)

            if answer.startswith("[Ollama ERROR") or "HYPOTHESIS" not in answer:
                continue  # сбой модели или пустой ответ — пробуем следующую попытку

            print(f"  🔍 Evaluating attempt {attempt}...")
            verdict = evaluate(answer,
                               row["paper_a_abstract"],
                               row["paper_b_abstract"])
            print(f"     scores: llm={verdict['llm']} hard={verdict['hard']} "
                  f"novelty={verdict['novelty']} -> total={verdict['total']}")

            if verdict["passed"] and (best is None or verdict["total"] > best[0]):
                best = (verdict["total"], answer, verdict)
                if best[0] >= EARLY_EXIT_TOTAL:
                    print(f"  ⚡ Early exit: total={best[0]} — попытка "
                          f"{attempt+1} пропускается")
                    break

        # --- в отчёт попадает только лучшая прошедшая порог ---
        if best is None:
            print("  ❌ No candidate passed the quality gate — pair skipped.")
            continue

        total, answer, verdict = best
        print(f"  ✅ Best attempt kept (total={total})")

        results.append({
            "similarity": row["similarity"],
            "paper_a_title": row["paper_a_title"],
            "paper_a_url": row["paper_a_url"],
            "paper_b_title": row["paper_b_title"],
            "paper_b_url": row["paper_b_url"],
            "hypothesis": answer,
            "quality_total": total,
            "quality_llm": verdict["llm"],
            "quality_hard": verdict["hard"],
            "quality_novelty": verdict["novelty"],
            "quality_cross": verdict["cross"],
            "quality_cliche": verdict["cliche"],
        })

        # промежуточное сохранение после КАЖДОЙ пары: сбой/прерывание
        # на 14-й паре больше не уничтожает три часа работы
        pd.DataFrame(results).to_csv("output/hypotheses.csv", index=False)
        print(f"  💾 Сохранено в output/hypotheses.csv ({len(results)} гипотез)")

    # сортируем по итоговой оценке — лучшие сверху
    out_df = pd.DataFrame(results)
    if len(out_df) > 0:
        out_df = out_df.sort_values("quality_total", ascending=False)
    out_df.to_csv("output/hypotheses.csv", index=False)

    with open("output/hypotheses_report.md", "w", encoding="utf-8") as f:
        f.write("# Generated cross-disciplinary hypotheses\n\n")
        f.write(f"Generated: {pd.Timestamp.now():%Y-%m-%d %H:%M}\n\n")
        for i, row in out_df.reset_index(drop=True).iterrows():
            f.write(f"## Hypothesis {i+1} "
                    f"(quality={row['quality_total']}, similarity={row['similarity']})\n\n")
            f.write(f"**Paper A:** [{row['paper_a_title']}]({row['paper_a_url']})\n\n")
            f.write(f"**Paper B:** [{row['paper_b_title']}]({row['paper_b_url']})\n\n")
            f.write(f"{row['hypothesis']}\n\n---\n\n")

    print(f"\n✅ Done! {len(out_df)} of {len(pairs_df)} pairs passed the quality gate.")
    print("   Saved to output/hypotheses_report.md")
    if len(out_df) == 0:
        print("   💡 Nothing passed — напишите Алисе, не меняйте порог вручную.")
