#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
from flight_search import FlightSearch
from data_manager import DataManager
from datetime import datetime,timedelta
import flight_data
from notification_manager import NotificationManager

#now that's something!
from pprint import pprint

data_manager = DataManager()
sheet_data = data_manager.get_destination_data()
flight_search = FlightSearch()
ORIGIN_CITY_IATA = "LON"
notif = NotificationManager()

# pprint(sheet_data)
for city in sheet_data:
    if city["iataCode"] == "":
        city["iataCode"] = flight_search.get_destination_code(city["city"])

data_manager.destination_data = sheet_data
data_manager.update_destination_codes()


"""searching for flights"""
tomorrow = datetime.now() + timedelta(days=1)
six_month_from_today = datetime.now() + timedelta(days=(6 * 30))

for destination in sheet_data:
    print(f"Getting flights for {destination['city']}...")
    flights = flight_search.check_flights(
        ORIGIN_CITY_IATA,
        destination["iataCode"],
        from_time=tomorrow,
        to_time=six_month_from_today
    )
    cheapest_flight = flight_data.find_cheapest_flight(flights)
    print(f"{destination['city']}: £{cheapest_flight.price}")
    notif.send_sms(text= "Cheap flight Alert!"
                         f"only {cheapest_flight.price} to fly from"
                         f"{cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}"
                         f"on {cheapest_flight.out_date} to {cheapest_flight.return_date}")



pprint(sheet_data)