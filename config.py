# Which two different research fields to cross.
CATEGORY_A = "q-bio.NC"   # Neuroscience (Neurons and Cognition)
CATEGORY_B = "cs.LG"      # Machine Learning
CATEGORY_C = "cs.NE"      # Neural and Evolutionary Computing

# How many papers to download from each field
MAX_PAPERS_PER_CATEGORY = 150

# Similarity threshold (0.6-0.75 is optimal)
SIMILARITY_THRESHOLD = 0.35

# How many hypotheses to generate
NUM_HYPOTHESES = 15

# === LLM backend selection ===
# Option 1: "ollama" — free and local (harder to set up)
# Option 2: "groq" — free API with rate limits (easier)
LLM_BACKEND = "ollama"

# For Groq (if you chose LLM_BACKEND = "groq")
# Get a free key at https://console.groq.com/keys
GROQ_API_KEY = "paste your key here"
GROQ_MODEL = "llama-3.1-8b-instant"

# For Ollama (if you chose "ollama")
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "qwen7b"
EVAL_MODEL = "my-llama"
# For Polza.ai
POLZA_API_KEY = "paste your key here"
POLZA_MODEL = "meta-llama/llama-3.1-8b-instruct" 
# For ZvenoAI
ZVENO_API_KEY = "paste your key here"
ZVENO_MODEL = "nvidia/nemotron-3.5-lightning:free"

SIM_MIN_BAND = 0.40      # нижняя граница зоны отбора пар
SIM_MAX_BAND = 0.63      # верхняя граница: выше — почти одна область
MAX_USES_PER_PAPER = 2   # одна статья не более чем в двух парах за прогон

# === Week 02 knob: generator temperature ===
# Base temperature for hypothesis generation.
# The retry attempt uses T + TEMP_RETRY_DELTA (reproduces Week 01 at T=0.7:
# attempts were [0.7, 0.9] with best-kept selection).
GENERATOR_TEMPERATURE = 0.7
TEMP_RETRY_DELTA = 0.2