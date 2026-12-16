# Road Cross-Section Structure Chain Extraction

Selected data and evaluation code for the study *Knowledge Graph-Guided Road Cross-Section Structure Chain Extraction from Urban Street-View Imagery*.

## Contents

- `Dataset/`: reference structure chains for 110 evaluation images, 55 scene pairs, data split lists, and class mappings.
- `Code/`: knowledge graph triples, evaluation and statistical analysis scripts, and saved predictions and results.

The detection split lists contain 639 training, 72 validation, and 79 test IDs. The structure training and validation lists contain a selected public subset of 506 and 126 IDs, respectively, rather than the complete historical training partitions. The detection split lists contain a known cross-split duplicate. Original images, detection annotations, and semantic masks are not included in this version pending redistribution and privacy review.

## Usage

From the repository root, run:

```bash
python -m pip install -r requirements.txt
python Code/evaluate.py --output outputs/evaluation
python Code/statistics.py --profile E7_2 --output outputs/statistics
```

Use new output directories for each run. Statistical profiles E6, E7, and E7_2 are supported.

## Scope

The supplied scripts reproduce evaluation metrics and statistical analyses from saved predictions. Full model training and inference code and model weights are not included.

This version is pending author and supervisor approval. Redistribution terms have not yet been assigned.
