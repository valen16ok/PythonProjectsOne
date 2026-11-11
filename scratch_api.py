from urllib import response

import requests

# response = requests.get("https://api.github.com")
# print(response.status_code)
# print(response.json())

# try:
#     response = requests.get("https://api.github.com", timeout= 0.001)
#     response.raise_for_status()
# except requests.exceptions.RequestException as e:
#     print(f"Request Failed: {type(e).__name__}: {e}")

import os
from dotenv import load_dotenv

# load_dotenv()
#
# print(os.getenv("WEATHER_API_KEY"))

# response = requests.get(
#     "https://api.openweathermap.org/geo/1.0/direct",
#     params={"q": "Lagos", "limit": 1, "appid": "66056bad421d95796ed40fb0a3906869"},
#     timeout=5
# )
#
# print(response.status_code)
# print(response.json())

# requests.get(
#     "https://api.openweathermap.org/data/2.5/weather",
#     params={"lat": "", "lon": "", "appid": "", "units": "metric"},
#     timeout=5
# )

# response_two = requests.get(
#     "https://api.openweathermap.org/data/2.5/weather",
#     params={"lat": 5, "lon": 5, "appid": "66056bad421d95796ed40fb0a3906869", "units": "metric"},
#     timeout=5
# )
#
# print(response_two.json())
# print(response_two.json()['weather'][0]['id'])
# print(response_two.json()['weather'][0]['main'])
# print(response_two.json()['weather'][0]['description'])

# result = requests.get(
#     "https://api.openweathermap.org/geo/1.0/direct",
#     params={"q": "Lagos", "limit": 1, "appid": "66056bad421d95796ed40fb0a3906869"},
#     timeout=15
# )
#
# print(result.json())

import requests

response_two = requests.get(
    "https://api.frankfurter.dev/v2/rates",
    timeout=5
)

print(response_two.json()) #This API returns a list of dictionaries.

