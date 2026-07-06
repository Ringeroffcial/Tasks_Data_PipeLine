from Fetch_data import fetch_data
from extract_data import extract_data
from transform_data import transform_data
from load_data import load_data
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

def main():
    """Main function to fetch and display data."""
    try:
        # Fetch data from API
        data = fetch_data()
        
        if data is None:
            logger.error("No data fetched from API")
            return
        
        # Extract/process data
        df = extract_data(data)
        
        if df is not None:
            # Transform data
            df = transform_data(df)
            
        if df is not None:
            # Load data
            records_loaded = load_data(df)
            logger.info(f"Successfully processed {len(df)} records")
            print(f"\n📊 First 5 records:")
            print(df.head())
            print(f"\n📈 Data shape: {df.shape}")
            print(f"📋 Columns: {list(df.columns)}")
        else:
            logger.error("Failed to process data")
            
    except Exception as e:
        logger.error(f"An error occurred in the main function: {e}")

if __name__ == "__main__":
    main()