import mlflow
import logging

from app.core.config import settings

logger = logging.getLogger(__name__)


class MLflowProvider:
    def __init__(self):
        mlflow.set_tracking_uri(settings.MLFLOW_TRACKING_URI)
        mlflow.set_experiment(settings.MLFLOW_EXPERIMENT_NAME)
    
    def get_active_run_id(self) -> str:
        active_run = mlflow.active_run()
        if active_run:
            return active_run.info.run_id
        
        with mlflow.start_run(run_name="api_request") as run:
            return run.info.run_id
        
    def log_diagnosis(self, request_data: dict, response_data: dict, latency: float):

        with mlflow.start_run(nested=True):
            mlflow.log_params(request_data)
            mlflow.log_metric("latency", latency)
            mlflow.log_text(response_data["diagnosis"], "diagnosis.txt")
            return mlflow.active_run().info.run_id

mlflow_provider = MLflowProvider()