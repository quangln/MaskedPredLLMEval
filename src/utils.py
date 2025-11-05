# src/utils.py
import random
import nltk
import pandas as pd
from pathlib import Path
from typing import List, Tuple

nltk.download('punkt', quiet=True)

def read_sentences(path: Path) -> List[str]:
    with open(path, "r", encoding="utf-8") as f:
        lines = [l.strip() for l in f if l.strip()]
    return lines

def mask_random_token(sentence: str, mask_token: str = "[MASK]") -> Tuple[str, str]:
    """
    Tokenize sentence and replace one random token (alpha-only, length>2) with mask_token.
    Return (masked_sentence, masked_token).
    """
    tokens = nltk.word_tokenize(sentence)
    candidates = [i for i,t in enumerate(tokens) if t.isalpha() and len(t) > 2]
    if not candidates:
        # fallback: mask the first alphabetic token or last token
        for i,t in enumerate(tokens):
            if t.isalpha():
                candidates = [i]; break
        if not candidates:
            return sentence, ""
    idx = random.choice(candidates)
    masked_token = tokens[idx]
    tokens[idx] = mask_token
    masked_sentence = " ".join(tokens)
    return masked_sentence, masked_token

def write_masked_csv(records: List[dict], out_path: Path):
    df = pd.DataFrame.from_records(records)
    df.to_csv(out_path, index=False)
