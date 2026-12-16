# Road Cross-Section Structure Chain Extraction

Selected evaluation code and results for *Knowledge Graph-Guided Road Cross-Section Structure Chain Extraction from Urban Street-View Imagery*.

## Repository contents

- `Code/knowledge_graph/`: road knowledge graph triples.
- `Code/evaluate.py` and `Code/metrics_core.py`: structure chain evaluation.
- `Code/statistics.py` and `Code/config/`: statistical analysis.
- `Code/results/`: saved predictions and evaluation results.

## Dataset

Zenodo: [10.5281/zenodo.25236811](https://doi.org/10.5281/zenodo.25236811). The DOI has been reserved; the annotation release is pending publication.

The release contains reference structure chains for 110 evaluation images, class mappings, evaluation image IDs, and 55 road-scene pairs. Original images, semantic masks, and training and validation datasets are not included.

## Usage

Install the dependencies from the repository root:

```bash
python -m pip install -r requirements.txt
```

After publication, download `annotations.zip` from Zenodo and extract its contents into `Dataset/Evaluation110/` relative to the repository root. The directory should contain `structure_chains/` and `scene_pairs.csv`. Keep the original filenames.

```bash
python Code/evaluate.py --output outputs/evaluation
python Code/statistics.py --profile E7_2 --output outputs/statistics
```

Use new output directories for each run. Statistical profiles `E6`, `E7`, and `E7_2` are supported.

## Scope

The scripts verify saved predictions and do not generate predictions from images. Full model training and inference implementations and model weights are not included. These materials support evaluation-level verification, not full model reproduction.
