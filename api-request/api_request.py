import requests, time

api_key = ''
location = ''
api_url = f'http://api.weatherstack.com/current?access_key={api_key}&query={location}'

def fetch_data(retries=3, backoff=5):
    for attempt in range(retries):
        try:
            response = requests.get(api_url)
            data = response.json()

            # Weatherstack sometimes returns an error payload instead of raising
            if "success" in data and data["success"] is False:
                print(f"API error: {data['error']['info']}")
                time.sleep(backoff * (attempt + 1))  # exponential backoff
                continue

            return data  # valid weather data

        except requests.exceptions.RequestException as e:
            print(f"Request error: {e}")
            time.sleep(backoff * (attempt + 1))

    return None  # after retries fail

full_data = fetch_data()
if full_data:
    print("Full weather data (JSON):")
    print(full_data)
else:
    print("No valid data received after retries.")
