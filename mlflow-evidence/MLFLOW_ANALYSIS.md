# MLflow — Experiment Tracking and Model Registry

## Overview

- MLflow experiments: **11**
- Recorded runs: **46**
- Finished runs: **41**
- Failed runs: **5**
- Registered model names: **5**
- Model versions represented in export: **5**

## Experiment breakdown

| Experiment | Runs | Finished | Failed |
|---|---:|---:|---:|
| tp8-explicabilite | 1 | 1 | 0 |
| tp6-automl-deploiement | 2 | 2 | 0 |
| tp5-automl | 3 | 3 | 0 |
| medicaments-pipeline4 | 1 | 0 | 1 |
| medicaments-pipeline | 14 | 13 | 1 |
| medicaments-exploration | 5 | 5 | 0 |
| tp3-registre | 4 | 3 | 1 |
| tp2-pipeline | 8 | 7 | 1 |
| tp1-decouverte | 6 | 6 | 0 |
| fraude-detection | 1 | 1 | 0 |
| Default | 1 | 0 | 1 |

## Recorded metrics

The following metric names were found in the recorded runs:

- `duree_entrainement_s`
- `duree_s`
- `ecart_fausses_alertes`
- `f1`
- `f1_generique`
- `f1_test`
- `precision`
- `precision_generique`
- `rappel_generique`
- `recall`
- `roc_auc`
- `training_accuracy_score`
- `training_f1_score`
- `training_log_loss`
- `training_precision_score`
- `training_recall_score`
- `training_roc_auc`
- `training_score`

## Registered models

| Model | Version | Status |
|---|---:|---|
| fraude-flaml | 1 | READY |
| fraude-h2o | 1 | READY |
| fraude-tp1 | 1 | READY |
| fraude-tp2 | 1 | READY |
| medicament-generique | 3 | READY |

## Interpretation

The tracking database contains 11 experiments and 46 recorded runs.
41 runs completed successfully and 5 runs failed.

Failed runs are retained in the analysis rather than excluded. Their presence provides evidence of experiment execution and the need for validation and debugging.

The exported registry records contain model names, versions, statuses and associated run IDs. Lifecycle stages were not available in the export.

## Reproducibility

The original SQLite tracking database and local artifact storage are retained locally. This repository contains portable metadata exports rather than the complete tracking backend.

MLflow version: 3.16.1
Tracking backend: SQLite
Artifact storage: Local filesystem
