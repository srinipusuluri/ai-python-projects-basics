#!pip install requests  # remove comment to install in case you get an error
import requests  # External library for web requests
city = input("Enter a city name: ")  # Read city
url = "https://wttr.in/" + city + "?format=j1"  # Build weather service URL
response = requests.get(url, timeout=20)  # Request weather data
weather_data = response.json()  # Convert JSON response into Python dictionaries/lists
current = weather_data["current_condition"][0]  # Select current conditions
print("Temperature (C):", current["temp_C"])
print("Description:", current["weatherDesc"][0]["value"])
print("Humidity:", current["humidity"], "%")
