import requests
import os
from dotenv import load_dotenv

load_dotenv()

""" Weather api link : https://www.weatherapi.com/"""

weather_key = os.getenv("WEATHER_API_KEY")

APIKey = weather_key
class WeatherAPI:

    print(f"WeatherAPI get accessed......")

    def __init__(self,search_name):
        self.s_name = search_name

        CITY_NAME = search_name
        print(f"Fetching data : {CITY_NAME}")

        params = {
            "key" : APIKey,
            "q" : CITY_NAME,
            "aqi" : "no"
        }

        WeatherURL = "https://api.weatherapi.com/v1/current.json?"

        response = requests.get(url=WeatherURL,params=params)
        response.raise_for_status()

        data = response.json()

        city_name = data["location"]["name"]
        region = str(data["location"]["region"])

        c_temperature = float(data["current"]["temp_c"])
        f_temperature = float(data["current"]["temp_f"])
        humidity = float(data["current"]["humidity"])
        wind_speed = float(data["current"]["wind_kph"])
        status = str(data["current"]["condition"]["text"])
        icon = data["current"]["condition"]["icon"]
        is_it_rain = data["current"]["chance_of_rain"]
        uv = float(data["current"]["uv"])

        print("Loading.........")

        self.key_elements = (f"📍 City Name      : {city_name}\n"          
                             f"🗺️ Region         : {region}\n"
                             f"🌡️ Temperature °C : {c_temperature}\n"
                             f"🌡️ Temperature °F : {f_temperature}\n"
                             f"💧 Humidity       : {humidity}%\n"
                             f"💨 Wind Speed     : {wind_speed} kph\n"
                             f"⛅ Status         : {status}\n"
                             f"🌧️ Rain Chance    : {is_it_rain}%\n"
                             f"☀️ UV Index       : {uv}\n")
        print(f"Everything is ported to ui_dashboard")