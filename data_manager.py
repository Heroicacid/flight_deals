import requests
import os
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth
from pprint import pprint

load_dotenv()

PUT_ENDPOINT = "https://api.sheety.co/1b70599667194fd4fe5f1bc85a245dc7/flightDeals/prices/[Object ID]"
header = {
    "Authorization": f"Basic {os.environ["AUTH"]}"
}

class DataManager:
    #This class is responsible for talking to the Google Sheet.

    def __init__(self):
        self.get_destination_data()
        self.destination_data = {}

#we want this class to update the rows in the Google sheet.
#so no matter if we have sheet_data in the main.py, we should again create another version of
# sheet_data in this class so we can use it.
    def get_destination_data(self):
        response = requests.get(url= "https://api.sheety.co/1b70599667194fd4fe5f1bc85a245dc7/flightDeals/prices",
                                headers= header)

        response.raise_for_status()
        self.destination_data = response.json()["prices"]
        return self.destination_data

    def update_destination_codes(self):
        for city in self.destination_data:
            body = {
                "price": {
                    "iataCode": city["iataCode"]
                }
            }
            response = requests.put(url=f"https://api.sheety.co/1b70599667194fd4fe5f1bc85a245dc7/flightDeals/prices/{city["id"]}",
                                    json= body,
                                    headers= header)
            response.raise_for_status()
            print(response.text)
