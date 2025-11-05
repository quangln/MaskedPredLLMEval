

# BERT vs RoBERTa Masked-Word Evaluation

This repository evaluates masked-word prediction performance of BERT and RoBERTa on two small test sets (English and French). It demonstrates an **academic-oriented** repository layout with reproducible code, tests, and CI.

## Quickstart

1. Create Python environment (recommended: venv)
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
2. Put your raw datasets (one sentence per line) in:
- `data/raw/sentences_en.txt`
- `data/raw/sentences_fr.txt`

3. Prepare masked datasets and run experiment:
/run_experiment.sh
4. 
Results will be in `results/` and `data/processed/`.

## Reproducibility
- Random seed: 42
- Models: defaults in `src/config.py`

## Citation
If you use this code for a paper, please cite this repo (CITATION.cff included) and the HF models used.
