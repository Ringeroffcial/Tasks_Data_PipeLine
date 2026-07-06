import logging
import pandas as pd
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

def transform_data(df):
    """
    Transform data by adding audit columns and standardizing column names.
    
    Args:
        df: Input DataFrame from API with columns: userId, id, title, completed
        
    Returns:
        DataFrame with lowercase column names: userid, id, title, completed, ingested_at
    """
    try:
        if df.empty:
            logger.warning("DataFrame is empty. Nothing to transform.")
            return df
        
        # Rename columns to lowercase (PostgreSQL standard)
        df = df.rename(columns={
            'userId': 'userid'
        })
        
        # Add audit column
        df['ingested_at'] = datetime.now()
        
        logger.info(f"Data transformed successfully. Shape: {df.shape}")
        logger.info(f"Columns: {list(df.columns)}")
        return df
        
    except Exception as e:
        logger.error(f"Error transforming data: {e}")
        return None