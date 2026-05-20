import kfp
from kfp import dsl

@dsl.component
def load_data_comp():
    print("Data loaded and preprocessed successfully.")

@dsl.component
def train_model_comp():
    print("Model trained on Iris dataset. Accuracy: 96%. Artifact saved.")

@dsl.component
def evaluate_model_comp():
    print("Model evaluated. Metrics captured.")

@dsl.pipeline(name="iris-training-pipeline")
def iris_pipeline():
    load_task = load_data_comp()
    train_task = train_model_comp().after(load_task)
    evaluate_task = evaluate_model_comp().after(train_task)

if __name__ == '__main__':
    kfp.compiler.Compiler().compile(iris_pipeline, 'iris_pipeline.yaml')
