import re
import json
import os
import requests
from config import OLLAMA_URL, OLLAMA_MODEL, EVAL_MODEL

# ---------- 1. Оценка моделью по рубрике (с якорями калибровки) ----------

RUBRIC_PROMPT = """You are a strict scientific reviewer. Rate the following
research hypothesis on 5 criteria, each 1-5 (5 = best):
- testability: does it propose a concrete experiment or measurement?
- grounding: does it genuinely build on BOTH source papers? Every factual
  claim about the papers must be supported by their abstracts below; if the
  hypothesis asserts something the abstracts do not mention, lower grounding.
- novelty: would this be a new finding, or an obvious incremental idea?
- specificity: does it name concrete mechanisms, variables, conditions?
- cross_domain: 5 if the two papers are from CLEARLY DIFFERENT research
  areas (different methods, different communities); 1 if they are from the
  SAME subfield (e.g. two papers about LLM agents, or two papers about EEG
  decoding); 3 ONLY if they genuinely share methods or datasets. Be decisive:
  when the areas clearly differ or clearly match, choose 5 or 1 — do not
  default to the middle value.

Calibration anchors — use the FULL 1-5 range, do not default to 4:
- A hypothesis that merely restates a known idea or proposes a vague
  combination ("combine X with Y") scores 1-2 on novelty and specificity.
- A hypothesis naming concrete mechanisms, a dataset and a metric scores
  4-5 on specificity and testability.
- If the HOW TO TEST section lacks numbers, metrics or datasets, that is
  specificity 2 at most.

Answer ONLY with valid JSON, no other text:
{{"testability": N, "grounding": N, "novelty": N, "specificity": N, "cross_domain": N}}

HYPOTHESIS:
{hyp}

SOURCE PAPER 1 ABSTRACT: {a1}

SOURCE PAPER 2 ABSTRACT: {a2}"""

def ask_ollama(prompt: str, temperature: float = 0.3) -> str:
    try:
        r = requests.post(OLLAMA_URL, json={
            "model": EVAL_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": temperature,
                        "num_predict": 200,
                        "num_ctx": 2048},
        }, timeout=900)
        r.raise_for_status()
        return r.json().get("response", "").strip()
    except Exception as e:
        print(f"  [quality_gate] LLM call failed: {type(e).__name__}: {e}")
        return ""

def parse_scores(text: str):
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return None
    try:
        s = json.loads(m.group())
        keys = ("testability", "grounding", "novelty", "specificity", "cross_domain")
        return [float(s[k]) for k in keys]
    except (KeyError, ValueError, TypeError):
        return None

# ---------- 2. Программные проверки текста ----------

def specificity_hard(hyp: str) -> float:
    m = re.search(r"HOW TO TEST:?(.*?)(?:NOVELTY:|$)", hyp, re.S | re.I)
    text = m.group(1) if m else hyp
    score = 0
    if re.search(r"\d", text):
        score += 2
    if re.search(r"\b(measure|quantify|compare|correlate|evaluate|benchmark)\w*\b", text, re.I):
        score += 2
    if re.search(r"\b(F1|MAE|MSE|AUC|accuracy|benchmark|dataset)\b", text, re.I):
        score += 1
    return score  # 0..5

# ---------- 3. Общий энкодер: novelty + дедупликация ----------

PAPERS_CSV = "output/papers.csv"
EMBED_CACHE = "output/paper_embeddings.npy"

def _detect_model_name():
    """Тот же энкодер, что и в шаге 2; если не найдём — дефолт."""
    try:
        with open("2_embed_and_find_pairs.py", encoding="utf-8") as f:
            src = f.read()
        # ищем именно ВЫЗОВ с круглой скобкой: строка импорта не подойдёт
        marker = "SentenceTransformer("
        idx = src.find(marker)
        if idx != -1:
            tail = src[idx + len(marker):]
            end = tail.find(")")
            if end != -1:
                name = tail[:end].strip().strip('"').strip("'")
                if name and name.isalnum() is not False and " " not in name and "\n" not in name:
                    return name
    except Exception:
        pass
    return "all-MiniLM-L6-v2"

_embedder = None
_corpus_texts = None
_corpus_emb = None

def _load_embedder():
    global _embedder
    if _embedder is None:
        from sentence_transformers import SentenceTransformer
        _embedder = SentenceTransformer(_detect_model_name())
    return _embedder

def _load_corpus():
    global _corpus_texts
    if _corpus_texts is None:
        import pandas as pd
        df = pd.read_csv(PAPERS_CSV)
        cols = {c.lower(): c for c in df.columns}
        title_col = cols.get("title", df.columns[0])
        abs_col = cols.get("abstract")
        texts = df[title_col].fillna("").astype(str)
        if abs_col:
            texts = texts + ". " + df[abs_col].fillna("").astype(str)
        _corpus_texts = texts.tolist()
    return _corpus_texts

def _corpus_embeddings():
    global _corpus_emb
    if _corpus_emb is None:
        import numpy as np
        if os.path.exists(EMBED_CACHE):
            _corpus_emb = np.load(EMBED_CACHE)
            if len(_corpus_emb) == len(_load_corpus()):
                return _corpus_emb
        print(f"  [quality_gate] кодируем корпус ({len(_load_corpus())} статей) — "
              f"один раз, дальше из кэша {EMBED_CACHE}")
        model = _load_embedder()
        _corpus_emb = model.encode(_load_corpus(),
                                   batch_size=32, show_progress_bar=False)
        np.save(EMBED_CACHE, _corpus_emb)
    return _corpus_emb

def _cos(a, B):
    import numpy as np
    return (B @ a) / (np.linalg.norm(B, axis=1) * np.linalg.norm(a) + 1e-9)

def max_similarity(text: str, others) -> float:
    """Максимальная косинусная близость text к списку others. Для дедупликации."""
    others = [o for o in others if o]
    if not others:
        return 0.0
    model = _load_embedder()
    vs = model.encode([text] + others, show_progress_bar=False)
    sims = _cos(vs[0], vs[1:])
    return float(sims.max())

def _sim_to_novelty(sim: float) -> float:
    if sim < 0.35:
        return 5.0
    if sim < 0.45:
        return 4.0
    if sim < 0.55:
        return 3.0
    if sim < 0.65:
        return 2.0
    return 1.0

def _embedding_novelty(hyp, a1, a2):
    import numpy as np
    model = _load_embedder()
    corpus = _load_corpus()
    emb = _corpus_embeddings()
    hv = model.encode([hyp], show_progress_bar=False)[0]
    sims = _cos(hv, emb)
    # Исходные статьи пары исключаем: гипотеза построена на них,
    # их высокое сходство — не признак «уже сделано».
    for ref in (a1, a2):
        if ref:
            rv = model.encode([ref], show_progress_bar=False)[0]
            rsims = _cos(rv, emb)
            sims = np.where(rsims > 0.95, -1.0, sims)
    i = int(sims.argmax())
    best_sim = float(sims[i])
    novelty = _sim_to_novelty(best_sim)
    print(f"  [quality_gate] embedding novelty: best_sim={best_sim:.2f} -> {novelty}")
    print(f"  [quality_gate]   closest: {corpus[i][:90]}")
    return novelty

# ---------- 4. Итоговая оценка ----------

def novelty_check(hyp: str, a1: str = "", a2: str = ""):
    """Возвращает (novelty, source)."""
    try:
        return _embedding_novelty(hyp, a1, a2), "embeddings"
    except Exception as e:
        print(f"  [quality_gate] embedding failed: {type(e).__name__}: {e} "
              f"-> нейтральная novelty 3.0")
        return 3.0, "neutral"

CLICHE = re.compile(r"(may|might) (be|seem) non-obvious to specialists", re.I)

def evaluate(hyp: str, a1: str, a2: str) -> dict:
    raw = ask_ollama(RUBRIC_PROMPT.format(hyp=hyp, a1=a1[:600], a2=a2[:600]))
    scores = parse_scores(raw)
    llm_score = sum(scores[:4]) / 4 if scores else 0.0
    cross = scores[4] if scores else 1.0
    hard = specificity_hard(hyp)
    nov, nov_src = novelty_check(hyp, a1, a2)
    total = (0.30 * llm_score + 0.20 * hard +
             0.30 * (nov + 1) + 0.20 * cross)
    cliche = 0.4 if CLICHE.search(hyp) else 0.0
    total = max(0.0, total - cliche)
    return {"llm": round(llm_score, 2),
            "hard": hard,
            "novelty": round(nov, 2),
            "novelty_source": nov_src,
            "cross": cross,
            "cliche": cliche,
            "total": round(total, 2),
            "passed": total >= 3.0}
