# Road Cross-Section Structure Chain Extraction

Selected evaluation code and results for *Knowledge Graph-Guided Road Cross-Section Structure Chain Extraction from Urban Street-View Imagery*.

## Repository contents

- `Code/knowledge_graph/road_kg_triples.json`: knowledge-graph triples.
- `Code/evaluate.py` and `Code/metrics_core.py`: structure-chain evaluation.
- `Code/statistics.py` and `Code/config/statistics_profiles.json`: scene-level bootstrap confidence intervals and paired significance tests.
- `Code/results/`: per-image predictions, reference chains and overall evaluation results for E6, E7 and E7_2.

Only partial code is provided. Full model training and inference code, model weights and core extraction implementations are not included. The scripts evaluate saved predictions; they do not generate predictions from images.

## Dataset

The dataset is provided separately through Zenodo: [10.5281/zenodo.25236811](https://doi.org/10.5281/zenodo.25236811).

**Status: the DOI has been reserved; the dataset is still being uploaded and has not been formally published. The link may not resolve until publication.**

The prepared data package contains:

| Data | Scope and annotations |
| --- | --- |
| Detection | 790 images with Pascal VOC XML bounding-box annotations; 639 training, 72 validation and 79 test images. |
| Structure training/validation | 506 training and 126 validation images with semantic masks and split lists. |
| Independent evaluation | 110 images with semantic masks and researcher-confirmed A_current_GT structure-chain labels, grouped into 55 confirmed road-scene pairs. |

Class mappings and split lists accompany the data. Semantic masks use indexed class labels; evaluation chains use seven road-component categories. The 506/126 release is a selected subset of historical training/validation data, not the complete training data used by every model. Training data and supervision differ between methods. Independent manually reviewed structure-chain labels are supplied for the evaluation set, not the training/validation images.

Known limitations include pixel-identical detection images across training and validation (IDs 554 and 553), additional within-split duplicates, and within-split duplicates in the structure data. These splits are preserved rather than silently deduplicated. The researchers confirmed evaluation-scene independence and the 55 scene pairs. Consult the published Zenodo record for final file contents and reuse terms.

## Usage

Requires Python 3.10 and NumPy. From the repository root:

```bash
python -m pip install -r requirements.txt
```

After the Zenodo dataset is published, download and extract its evaluation labels and scene-pair table into the following local layout. These data files are not included in this GitHub repository:

```text
<repository root>/
  Code/
  Dataset/
    Evaluation110/
      structure_chains/
        <image_id>.json
      scene_pairs.csv
```

Keep all 110 JSON labels and their original filenames. Then run:

```bash
python Code/evaluate.py --output outputs/evaluation
python Code/statistics.py --profile E7_2 --output outputs/statistics
```

Output directories must not already exist. Evaluation defaults to `Code/results/E7_2_per_sample.csv`; use `--predictions Code/results/E6_per_sample.csv` or `--predictions Code/results/E7_per_sample.csv` for other results. Statistical profiles are `E6`, `E7` and `E7_2`. Evaluation and statistical recomputation require the downloaded labels; image files are not needed for these commands. Follow the reuse terms accompanying the final dataset release.
