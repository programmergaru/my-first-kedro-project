"""
This module defines the data_processing pipeline.
"""
from kedro.pipeline import Pipeline, node
from .nodes import clean_data, add_features, aggregate_data


def create_pipeline(**kwargs) -> Pipeline:
    """
    Create the data processing pipeline.
    
    Returns:
        A Pipeline object containing all nodes
    """
    return Pipeline(
        [
            node(
                func=clean_data,
                inputs="raw_customer_data",
                outputs="intermediate_cleaned_data",
                name="clean_raw_data",
            ),
            node(
                func=add_features,
                inputs=["intermediate_cleaned_data", "params:data_processing"],
                outputs="intermediate_featured_data",
                name="add_features",
            ),
            node(
                func=aggregate_data,
                inputs=["intermediate_featured_data", "params:data_processing"],
                outputs="final_output",
                name="aggregate_data",
            ),
        ]
    )