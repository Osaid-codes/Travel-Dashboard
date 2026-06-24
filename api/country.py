import requests
import os
from dotenv import load_dotenv

load_dotenv()

""" I have use Rest Countries Api key, here is the link for its documentation Link :https://restcountries.com/ """

currency_key = os.getenv("COUNTRY_API_KEY")

APIKey = currency_key

class CountryAPI:

    def __init__(self,search_name):
        self.c_search = search_name

        print(f"Fetching Country Data : {search_name}")

        SEARCH_COUNTRY = self.c_search
        URL = "https://api.restcountries.com/countries/v5?"

        headers = {
            'Authorization': f'Bearer {APIKey}'
        }
        params = {
            "q" : SEARCH_COUNTRY
        }

        response = requests.get(url=URL,params=params,headers=headers)

        data = response.json()

        print(f"Loading........")

        country_name = data["data"]["objects"][0]["names"]["common"]
        country_code = data["data"]["objects"][0]["codes"]["alpha_3"]
        capital = data["data"]["objects"][0]["capitals"][0]["name"]
        flag_icon = data["data"]["objects"][0]["flag"]["url_png"]
        population = data["data"]["objects"][0]["population"]
        area_km = data["data"]["objects"][0]["area"]["kilometers"]
        calling_code = data["data"]["objects"][0]["calling_codes"][0]

        print("Data is ported to UIDashboard")

        self.key_country_elements = (f"Country Name : {country_name}\n"
                                     f"Capital      : {capital}\n"
                                     f"Country Code : {country_code}\n"
                                     f"Calling Code : {calling_code}\n"
                                     f"Population   : {population}\n"
                                     f"Area         : {area_km}\n"
                                    )
        print(f"Successful ..........✅")