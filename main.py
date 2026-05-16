import os
from datetime import datetime

import requests
from dotenv import load_dotenv


# Load environment variables from .env
load_dotenv()

# Retrieve API key
API_KEY = os.getenv("OWM_API_KEY")

# Base URL
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_units():
    """
    Ask the user for temperature units.
    Returns:
        tuple: API units parameter and display symbol
    """
    while True:
        print("\nChoose temperature units:")
        print("1. Fahrenheit")
        print("2. Celsius")

        choice = input("Enter choice (1 or 2): ").strip()

        if choice == "1":
            return "imperial", "°F"
        elif choice == "2":
            return "metric", "°C"
        else:
            print("Invalid choice. Please try again.")


def fetch_weather(city, units):
    """
    Fetch weather data from OpenWeatherMap.

    Args:
        city (str): City name
        units (str): imperial or metric

    Returns:
        dict or None
    """
    params = {
        "q": city,
        "appid": API_KEY,
        "units": units
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)

        # Raise exception for bad status codes
        response.raise_for_status()

        return response.json()

    except requests.exceptions.HTTPError:
        print("Error: City not found or invalid request.")
    except requests.exceptions.ConnectionError:
        print("Error: Network connection problem.")
    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
    except requests.exceptions.RequestException as e:
        print(f"Unexpected error: {e}")

    return None


def display_weather(data, unit_symbol):
    """
    Display weather information neatly.
    """

    city = data.get("name", "Unknown")
    country = data.get("sys", {}).get("country", "Unknown")

    weather_description = data.get("weather", [{}])[0].get(
        "description",
        "No description"
    )

    temperature = data.get("main", {}).get("temp", "N/A")
    feels_like = data.get("main", {}).get("feels_like", "N/A")
    humidity = data.get("main", {}).get("humidity", "N/A")

    wind_speed = data.get("wind", {}).get("speed", "N/A")

    sunrise_timestamp = data.get("sys", {}).get("sunrise")
    sunset_timestamp = data.get("sys", {}).get("sunset")

    sunrise = datetime.fromtimestamp(sunrise_timestamp).strftime("%I:%M:%S %p")
    sunset = datetime.fromtimestamp(sunset_timestamp).strftime("%I:%M:%S %p")

    print("\n" + "=" * 40)
    print(f"Weather for {city}, {country}")
    print("=" * 40)

    print(f"Condition   : {weather_description.title()}")
    print(f"Temperature : {temperature}{unit_symbol}")
    print(f"Feels Like  : {feels_like}{unit_symbol}")
    print(f"Humidity    : {humidity}%")
    print(f"Wind Speed  : {wind_speed}")
    print(f"Sunrise     : {sunrise}")
    print(f"Sunset      : {sunset}")

    print("=" * 40)


def main():
    """
    Main program loop.
    """

    if not API_KEY:
        print("Error: No API key found.")
        return

    print("=== Console Weather App ===")

    while True:
        city = input("\nEnter a city name (or type 'exit' to quit): ").strip()

        if city.lower() == "exit":
            print("Goodbye!")
            break

        units, unit_symbol = get_units()

        weather_data = fetch_weather(city, units)

        if weather_data:
            display_weather(weather_data, unit_symbol)


if __name__ == "__main__":
    main()