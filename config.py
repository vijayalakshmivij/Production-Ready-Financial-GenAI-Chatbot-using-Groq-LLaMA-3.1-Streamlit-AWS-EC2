
import os

MODEL_NAME = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
MAX_TOKENS = 800
TEMPERATURE = 0.7
MEMORY_LIMIT = 7