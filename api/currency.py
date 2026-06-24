import requests

""" Frankfurter is totally free and it doesnt have an api, 
instead you can go to its documentation , link : https://frankfurter.dev/ """

class CurrencyAPI :

    def __init__(self,given_amount,from_opt_currency,to_opt_currency):

        AMOUNT = given_amount
        FROM_CURRENCY = from_opt_currency
        TO_CURRENCY = to_opt_currency

        URL = f"https://api.frankfurter.dev/v1/latest?amount={AMOUNT}&base={FROM_CURRENCY}&symbols={TO_CURRENCY}"

        response = requests.get(url=URL)
        response.raise_for_status()

        data = response.json()

        converted_amount = data["rates"][TO_CURRENCY]
        self.key_element = f" Output : {converted_amount}"