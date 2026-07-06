import logging
import pandas as pd

# Basic setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

def extract_data(data):
    """
    Extract and process data from API response.
    
    Args:
        data: JSON data from API
        
    Returns:
        DataFrame with extracted data
    """
    try:
        # Convert JSON to DataFrame
        df = pd.DataFrame(data)
        
        logger.info(f"Data extracted successfully: {len(df)} records")
        return df
        
    except Exception as e:
        logger.error(f"Error extracting data: {e}")
        return None