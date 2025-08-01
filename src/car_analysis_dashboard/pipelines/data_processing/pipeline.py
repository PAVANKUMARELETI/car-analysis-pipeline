from kedro.pipeline import Pipeline, node, pipeline

# The dot (.) tells Python to look in the current folder for node.py
from .node import clean_and_preprocess_cars, create_company_summary

def create_pipeline(**kwargs) -> Pipeline:
    """
    This is the main pipeline for the data processing layer.
    """
    return pipeline(
        [
            node(
                func=clean_and_preprocess_cars,
                inputs="raw_cars",
                outputs="cleaned_cars",
                name="clean_cars_node",
            ),
            node(
                func=create_company_summary,
                inputs="cleaned_cars",
                outputs="company_summary",
                name="create_company_summary_node",
            ),
        ]
    )