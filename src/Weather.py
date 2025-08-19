import requests
from colorama import Fore, Style
import argparse
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")  # Replace with your OpenWeatherMap API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

parser = argparse.ArgumentParser(description="CLI Weather App")
parser.add_argument("-c", "--city", help="City name (e.g., Delhi)")
parser.add_argument("-u", "--units", choices=["metric", "imperial"], default="metric")
args = parser.parse_args()


city = input("Enter city name: ")

# Parameters to send with the request
params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric"   # Use 'imperial' for Fahrenheit
}

# Send GET request to the API
response = requests.get(BASE_URL, params=params)

if response.status_code == 200:
    data = response.json()  # Convert response from JSON text to Python dict
    weather = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]

    print(Fore.CYAN + f"\nWeather in {city}: {weather}")
    print(Fore.YELLOW + f"Temperature: {temp}°C (feels like {feels_like}°C)")
    print(Fore.BLUE + f"Humidity: {humidity}%\n")

    with open("../weather_results.txt", "a") as file:
        file.write(f"City: {city}\n")
        file.write(f"Weather: {weather}\n")
        file.write(f"Temperature: {temp}°C (feels like {feels_like}°C)\n")
        file.write(f"Humidity: {humidity}%\n")
        file.write("-" * 30 + "\n")

else:
    print("Error fetching data. Check city name or API key.")

if response.status_code == 404:
    print("City not found.")
elif response.status_code == 401:
    print("Invalid API key.")
