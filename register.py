import mlflow
from mlflow import MlflowClient
mlflow.set_tracking_uri('http://127.0.0.1:5000')
RUN_ID = 'ccbd060c0d1e4e3cbdcfef60efac4890'
mv = mlflow.register_model(f'runs:/{RUN_ID}/model', 'fraude-tp1')
MlflowClient().set_registered_model_alias('fraude-tp1', 'production', mv.version)
print('version', mv.version, 'promue en production')
