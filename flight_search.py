import requests
import os
from dotenv import load_dotenv
from requests import HTTPError

load_dotenv()

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self):
        self.api_key = os.environ["KEYS"]
        self.api_secret = os.environ["SECRET"]
        self.token = self.get_new_token()

    def get_destination_code(self, cityname):

        params = {
            "keyword": f"{cityname}",
            "max": 1,
        }

        headers = {
            "Authorization": f"Bearer {self.token}"
        }
        response = requests.get(url= f"https://test.api.amadeus.com/v1/reference-data/locations/cities",
                                params = params,
                                headers= headers)

        try:
            code = response.json()[0]["data"]["iataCode"]
        except HTTPError:
            print("you have reached the rate limit")
        except IndexError:
            return "no code found"
        except KeyError:
            return "wrong city"

        return code

    def get_new_token(self):

        body = {
            "grant_type": "client_credentials",
            "client_id": self.api_key,
            "client_secret": self.api_secret
        }
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }

        response = requests.post(url= "https://test.api.amadeus.com/v1/security/oauth2/token", data= body, headers= headers)
        return response.json()["access_token"]


    def check_flights(self, origin_city_code, destination_city_code, from_time, to_time):
        headers = {"Authorization": f"Bearer {self.token}"}
        query = {
            "originLocationCode": origin_city_code,
            "destinationLocationCode": destination_city_code,
            "departureDate": from_time.strftime("%Y-%m-%d"),
            "returnDate": to_time.strftime("%Y-%m-%d"),
            "adults": 1,
            "nonStop": "true",
            "currencyCode": "GBP",
            "max": "10",
        }
        response = requests.get(
            url="https://test.api.amadeus.com/v2/shopping/flight-offers",
            headers=headers,
            params=query,
        )
        response.raise_for_status()
        return response.json()

