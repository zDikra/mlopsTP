# MLflow Experiment Tracking

This directory contains exported evidence from the local MLflow tracking environment.

## Contents

- `experiments/experiments.csv`: Registered experiment metadata.
- `experiments/runs.csv`: Run IDs, statuses, parameters, metrics and tags.
- `experiments/registered_models.csv`: Registered model versions and metadata.

## Environment

- MLflow 3.16.1
- SQLite tracking backend
- Local artifact storage

## Reproducibility

The original tracking database and local artifact directory are not included.
The exported CSV files provide a portable summary of the recorded experiments.
