import requests

def fetch_data():
    """Fetch data from an external API and return the response in JSON format."""
    try:
        url = "https://jsonplaceholder.typicode.com/todos"
        response = requests.get(url)
        print("Data fetched successfully")
        return response.json()
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None