#!/usr/bin/env bash
set -euo pipefail

# create processed masked datasets
python3 -m src.prepare_dataset --raw data/raw/sentences_en.txt --out data/processed/masked_en.csv --lang en
python3 -m src.prepare_dataset --raw data/raw/sentences_fr.txt --out data/processed/masked_fr.csv --lang fr

# run evaluation (will download models)
python3 -m src.evaluate --masked data/processed/masked_en.csv --out results/en_results --models bert-base-uncased roberta-large --topk 5
python3 -m src.evaluate --masked data/processed/masked_fr.csv --out results/fr_results --models bert-base-uncased roberta-large camembert-base --topk 5
