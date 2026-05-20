import mlflow

# Mock registering a model to MLflow Registry
print("Registering model 'IrisClassifier' to MLflow Model Registry...")
# mlflow.register_model(model_uri, "IrisClassifier")

print("Transitioning model stage from 'Staging' to 'Production'...")
# client.transition_model_version_stage(name="IrisClassifier", version=1, stage="Production")
print("Model is now live in Production stage!")
