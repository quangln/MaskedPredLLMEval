import pytest
from pathlib import Path
import pandas as pd
from src.evaluate import evaluate_dataset

@pytest.mark.skip(reason="Fast smoke test optional")
def test_evaluate_smoke(tmp_path):
    # tiny toy dataset
    df = pd.DataFrame([{"id": 0, "language": "en", "original": "This is a test", "masked": "This is [MASK]", "masked_token": "test"}])
    summary, preds = evaluate_dataset(df, "distilbert-base-uncased", topk=3)
    assert "topk" in summary
