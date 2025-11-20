"""
This is a boilerplate test file for pipeline 'data_processing'
generated using Kedro 1.0.0.
Please add your pipeline tests here.

Kedro recommends using `pytest` framework, more info about it can be found
in the official documentation:
https://docs.pytest.org/en/latest/getting-started.html
"""
import pandas as pd
from my_data_pipeline.pipelines.data_processing.nodes import clean_data


def test_clean_data():
    """Test that clean_data removes nulls and duplicates."""
    # Create sample data with duplicates and nulls
    raw_data = pd.DataFrame({
        'id': [1, 2, 2, 3, 4],
        'value': [10, 20, 20, None, 40]
    })
    
    # Run the cleaning function
    result = clean_data(raw_data)
    
    # Assertions
    assert len(result) == 3  # Should remove 1 duplicate and 1 null
    assert result['value'].isna().sum() == 0  # No nulls