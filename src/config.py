# src/config.py
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

DEFAULT_MODELS = {
    "bert": "bert-base-uncased",
    "roberta": "roberta-large",
    # optional french model
    "camembert": "camembert-base"   # you can change to 'camembert-base' or other HF model
}

SEED = 42
TOPK = 5
