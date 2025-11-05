# src/evaluate.py
import argparse
import pandas as pd
import numpy as np
from pathlib import Path
from transformers import pipeline, AutoTokenizer, AutoModelForMaskedLM
from tqdm import tqdm
from src.config import DEFAULT_MODELS, PROCESSED_DIR, TOPK, SEED
import random
random.seed(SEED)
np.random.seed(SEED)

def load_pipeline(model_name):
    # for some tokenizers (like RoBERTa) the mask token is different (<mask>) but pipeline handles it
    p = pipeline("fill-mask", model=model_name, tokenizer=model_name)
    mask_token = p.tokenizer.mask_token
    return p, mask_token

def evaluate_dataset(df: pd.DataFrame, model_name: str, topk:int=5):
    pipe, mask_token = load_pipeline(model_name)
    results = []
    hits_top1 = 0
    hits_topk = 0
    rr_sum = 0.0
    n = len(df)
    for _, row in tqdm(df.iterrows(), total=n):
        masked = row['masked']
        true_token = row['masked_token']
        # ensure mask token matches expected token for model (replace [MASK] if needed)
        text = masked.replace("[MASK]", mask_token)
        preds = pipe(text, top_k=topk)
        pred_tokens = [p['token_str'].strip() for p in preds]
        # Top-1
        if pred_tokens:
            if pred_tokens[0].lower() == true_token.lower():
                hits_top1 += 1
        # Top-k
        found_at = None
        for rank, t in enumerate(pred_tokens, start=1):
            if t.lower() == true_token.lower():
                found_at = rank
                break
        if found_at is not None:
            hits_topk += 1
            rr_sum += 1.0 / found_at
        results.append({
            "id": row["id"],
            "language": row["language"],
            "original": row["original"],
            "masked": masked,
            "true_token": true_token,
            "predictions": pred_tokens
        })
    summary = {
        "model": model_name,
        "n": n,
        "top1": hits_top1 / n,
        "topk": hits_topk / n,
        "mrr": rr_sum / n
    }
    return summary, pd.DataFrame(results)

def main(masked_csv: Path, out_dir: Path, models: list, topk:int=5):
    out_dir.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(masked_csv)
    summaries = []
    for m in models:
        print(f"Evaluating {m} on {masked_csv}")
        summary, per_sentence = evaluate_dataset(df, m, topk=topk)
        summaries.append(summary)
        per_sentence.to_csv(out_dir / f"predictions_{Path(m).name}.csv", index=False)
    pd.DataFrame(summaries).to_csv(out_dir / "summary.csv", index=False)
    print("Done. Summaries written to:", out_dir / "summary.csv")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--masked", type=str, required=True, help="path to masked csv")
    parser.add_argument("--out", type=str, default="results", help="output directory for predictions")
    parser.add_argument("--models", type=str, nargs="+", default=[DEFAULT_MODELS['bert'], DEFAULT_MODELS['roberta']])
    parser.add_argument("--topk", type=int, default=TOPK)
    args = parser.parse_args()
    main(Path(args.masked), Path(args.out), args.models, topk=args.topk)
