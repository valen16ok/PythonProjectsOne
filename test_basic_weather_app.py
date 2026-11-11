import pytest
import requests
from unittest.mock import patch, Mock
from basic_weather_app import (
    get_weather,
    get_coordinates,
    WeatherServiceError,
    RejectedAPIKeyError,
    CityNotFoundError,
    GetWeatherError,
)

def test_get_weather_returns_labelled_values():
    fake = Mock()
    fake.json.return_value = {
        "main" : {"temp" : 20.5, "humidity" : 80},
        "weather" : [{"description" : "clear-sky"}]
    }
    fake.raise_for_status.return_value = None

    with patch("basic_weather_app.requests.get", return_value=fake):
         result = get_weather(1.0, 2.0, "fake-key")

    assert result == {"Temperature" : 20.5 , "Humidity" : 80, "Description" : "clear-sky"}


def test_reply_missing_main_raises_weather_service_error():
    fake = Mock()
    fake.json.return_value = {
        "weather" : [{"description" : "clear-sky"}]
    }
    fake.raise_for_status.return_value = None

    with patch("basic_weather_app.requests.get", return_value=fake):
         with pytest.raises(WeatherServiceError):
              get_weather(1.0, 2.0, "fake-key")

def test_empty_weather_list_raises_weather_service_error():
    fake = Mock()
    fake.json.return_value = {
        "weather" : []
    }
    fake.raise_for_status.return_value = None

    with patch("basic_weather_app.requests.get", return_value=fake):
         with pytest.raises(WeatherServiceError):
              get_weather(1.0, 2.0, "fake-key")

def test_401_raises_rejected_api_key_error():
    fake = Mock()
    fake.json.return_value = {
        "main" : {"temp" : 20.5, "humidity" : 80},
        "weather" : [{"description" : "clear-sky"}]
    }

    fake.raise_for_status.side_effect = requests.exceptions.HTTPError(response=Mock(status_code=401))

    with patch("basic_weather_app.requests.get", return_value=fake):
         with pytest.raises(RejectedAPIKeyError):
              get_weather(1.0, 2.0, "fake-key")

def test_get_coordinates_function_which_returns_empty_array_from_json():
    fake = Mock()
    fake.json.return_value =  []

    with patch("basic_weather_app.requests.get", return_value=fake):
         with pytest.raises(CityNotFoundError):
              get_coordinates("Lagos", "fake-key")

def test_get_coordinates_function_which_returns_unexpected_reply():
    fake = Mock()
    fake.json.return_value = {
        "main" : {"temp" : 20.5, "humidity" : 80},
        "weather" : []
    }

    with patch("basic_weather_app.requests.get", return_value=fake):
         with pytest.raises(WeatherServiceError):
              get_coordinates("Lagos", "fake-key")

def test_that_500_error_from_get_weather_raises_weather_service_error():
    fake = Mock()
    fake.json.return_value = {
        "main" : {"temp" : 20.5, "humidity" : 80},
        "weather" : [{"description" : "clear-sky"}]
    }

#This line causes the fake to raise an exception when called, rather than return a value.
    fake.raise_for_status.side_effect = requests.exceptions.HTTPError(response=Mock(status_code=500))

    with patch("basic_weather_app.requests.get", return_value=fake):
         with pytest.raises(WeatherServiceError):
              get_weather(1.0, 2.0, "fake-key")

def test_that_empty_dict_in_get_weather_returns_get_weather_error():
    fake = Mock()
    fake.json.return_value = {}

    with patch("basic_weather_app.requests.get", return_value=fake):
         with pytest.raises(GetWeatherError):
              get_weather(1.0, 2.0, "fake-key")

def test_that_non_empty_list_in_get_weather_gives_get_weather_error():
    fake = Mock()
    fake.json.return_value = [0, 1, 2, 3, 4, 5]

    with patch("basic_weather_app.requests.get", return_value=fake):
         with pytest.raises(WeatherServiceError):
              get_weather(1.0, 2.0, "fake-key")

def test_that_empty_list_in_get_weather_returns_get_weather_error():
    fake = Mock()
    fake.json.return_value = []

    with patch("basic_weather_app.requests.get", return_value=fake):
         with pytest.raises(GetWeatherError):
              get_weather(1.0, 2.0, "fake-key")

def test_get_coordinates_return_lat_then_lon():
    fake = Mock()
    fake.json.return_value = [{"lat": 6.5, "lon": 3.4}]
    fake.raise_for_status.return_value = None

    with patch("basic_weather_app.requests.get", return_value=fake):
              assert get_coordinates("Lagos", "fake-key") == (6.5, 3.4)