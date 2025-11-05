# src/prepare_dataset.py
import random
from pathlib import Path
import csv
from src.utils import read_sentences, mask_random_token, write_masked_csv
from src.config import RAW_DIR, PROCESSED_DIR, SEED
import argparse

random.seed(SEED)

def prepare(raw_file: Path, out_file: Path, lang: str, mask_token: str = "[MASK]"):
    sents = read_sentences(raw_file)
    records = []
    for i, s in enumerate(sents):
        masked, token = mask_random_token(s, mask_token=mask_token)
        records.append({
            "id": i,
            "language": lang,
            "original": s,
            "masked": masked,
            "masked_token": token
        })
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    write_masked_csv(records, out_file)
    print(f"Wrote {len(records)} rows to {out_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw", type=str, required=True, help="raw input .txt path (one sentence per line)")
    parser.add_argument("--out", type=str, required=True, help="output masked csv path")
    parser.add_argument("--lang", type=str, required=True, help="language tag, e.g. en or fr")
    args = parser.parse_args()
    prepare(Path(args.raw), Path(args.out), args.lang)
