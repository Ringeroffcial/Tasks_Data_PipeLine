import requests
import time
import logging
from config.config import API_URL, TIMEOUT, MAX_RETRIES, RETRY_DELAY

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def fetch_data():
    for attempt in range(1,MAX_RETRIES + 1):
        try:
            logging.info(f"Attempt {attempt} to fetch data from {API_URL}")

            response = requests.get(API_URL, timeout=TIMEOUT)
            response.raise_for_status()  # Raise an error for bad responses (4xx and

            data = response.json()
            logging.info("Data fetched successfully.")
            return data
        except requests.exceptions.RequestException as e:
            logging.error(f"Error fetching data: {e}")
            if attempt < MAX_RETRIES:
                logging.info(f"Retrying in {RETRY_DELAY} seconds...")
                time.sleep(RETRY_DELAY)
            else:
                logging.error("Max retries reached. Exiting.")
                raise
if __name__ == "__main__":
    users = fetch_data()
    print(users)
