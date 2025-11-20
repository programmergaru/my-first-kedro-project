"""
This module contains the nodes for the data_processing pipeline.
"""
import pandas as pd
import logging

logger = logging.getLogger(__name__)


def clean_data(raw_data: pd.DataFrame) -> pd.DataFrame:
    """
    Clean raw data by removing nulls and duplicates.
    
    Args:
        raw_data: Raw input dataframe
        
    Returns:
        Cleaned dataframe
    """
    logger.info(f"Cleaning data. Initial shape: {raw_data.shape}")
    
    # Remove duplicates
    cleaned = raw_data.drop_duplicates()
    
    # Remove rows with null values
    cleaned = cleaned.dropna()
    
    logger.info(f"Data cleaned. Final shape: {cleaned.shape}")
    return cleaned


def add_features(cleaned_data: pd.DataFrame, params: dict) -> pd.DataFrame:
    """
    Add engineered features to the dataset.
    
    Args:
        cleaned_data: Cleaned dataframe
        params: Parameters from parameters.yaml
        
    Returns:
        Dataframe with new features
    """
    logger.info("Adding features...")
    
    df = cleaned_data.copy()
    
    # Example: Add a calculated column
    if 'price' in df.columns and 'quantity' in df.columns:
        df['total_value'] = df['price'] * df['quantity']
    
    # Use parameters
    multiplier = params.get('feature_multiplier', 1.0)
    df['adjusted_value'] = df.get('total_value', 0) * multiplier
    
    logger.info(f"Features added. New shape: {df.shape}")
    return df


def aggregate_data(featured_data: pd.DataFrame, params: dict) -> pd.DataFrame:
    """
    Aggregate data for final output.
    
    Args:
        featured_data: Data with features
        params: Parameters from parameters.yaml
        
    Returns:
        Aggregated dataframe
    """
    logger.info("Aggregating data...")
    
    group_by_col = params.get('group_by_column', 'category')
    
    if group_by_col in featured_data.columns:
        aggregated = featured_data.groupby(group_by_col).agg({
            'total_value': 'sum',
            'adjusted_value': 'mean'
        }).reset_index()
    else:
        aggregated = featured_data
    
    logger.info(f"Aggregation complete. Shape: {aggregated.shape}")
    return aggregated