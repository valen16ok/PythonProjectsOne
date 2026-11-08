import requests
import os
from dotenv import load_dotenv
load_dotenv()

class MissingAPIKeyError(Exception):
      pass

class CityNotFoundError(Exception):
      pass

class WeatherServiceError(Exception):
    pass

class RejectedAPIKeyError(Exception):
    pass

class GetWeatherError(Exception):
    pass

def get_api_key():
    key = os.getenv("WEATHER_API_KEY")
    if not key:
        raise MissingAPIKeyError("WEATHER_API_KEY is not set. Add it to your .env file.")
    return key

def get_coordinates(city, api_key):
       try:
        response = requests.get(
            "https://api.openweathermap.org/geo/1.0/direct",
            params={"q": city, "limit":1, "appid": api_key},
            timeout=15
        )

        response.raise_for_status()

       except requests.exceptions.HTTPError as em:
           if em.response.status_code == 401:
             raise RejectedAPIKeyError("The weather service rejected the API Key") from em
           raise WeatherServiceError("The weather service returned an error") from em
       except requests.exceptions.RequestException as em:
            raise WeatherServiceError("Could not reach the weather Service") from em

       results = response.json()

       if not results:
          raise CityNotFoundError(f"City {city} not found.")

       try:
           match = results[0]
           return match["lat"] , match["lon"]
       except(KeyError, IndexError, TypeError) as em:
           raise WeatherServiceError("The weather service sent an unexpected reply") from em

def get_weather(lat, lon , api_key):
    try:
        response = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"lat": lat, "lon": lon, "appid": api_key, "units": "metric"},
            timeout=15
        )

        response.raise_for_status()

    except requests.exceptions.HTTPError as em:
        if em.response.status_code == 401:
           raise RejectedAPIKeyError("The weather service rejected the API Key") from em
        raise WeatherServiceError("The Weather Service returned an error.") from em
    except requests.exceptions.RequestException as em:
        raise WeatherServiceError("Could not reach the weather Service") from em

    try:
        results = response.json()
    except (ValueError) as em:
         raise WeatherServiceError("The weather service sent an unexpected reply") from em

    if not results:
        raise GetWeatherError("Unable to get weather details for this city")

    try:
        return {
                "Temperature" : results['main']['temp'],
                "Humidity" : results['main']['humidity'],
                "Description" : results['weather'][0]['description']
               }
    except (ValueError, KeyError, IndexError, TypeError) as em:
        raise WeatherServiceError("The weather service sent an unexpected reply") from em

if __name__ == "__main__":
    try:
        api_key = get_api_key()
        city = input("Enter a city: ").strip()
        lat, lon  = get_coordinates(city,api_key)
        weather = get_weather(lat, lon, api_key)
        print(f"Temperature : {weather['Temperature']}\n"
              f"Humidity : {weather['Humidity']}\n"
              f"Description : {weather['Description']}")
    except CityNotFoundError as e:
        print(f"{e}")
    except WeatherServiceError as e:
        print(f"{e}")
    except RejectedAPIKeyError as e:
        print(f"{e}")
    except MissingAPIKeyError as e:
        print(f"{e}")
    except GetWeatherError as e:
        print(f"{e}")
