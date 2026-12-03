country = input("Add country name:")
visits = int(input("Number of visited countries:"))
list_of_cities = eval(input())

travel_log = [
    {"country": "france",
     "visits": 12,
     "cities":["paris", "lille", "Dijon"]
    },
    {"country": "germany",
     "visits": 5,
     "cities":["berlin","harmburg","stuttgart"]
    }
]
def add_new_country(country, visits, list_of_cities):
    newcountry = {}
    newcountry ["country"] = country
    newcountry["visits"] = visits
    newcountry["list_of_cities"]= list_of_cities
    travel_log.append(newcountry)
(add_new_country(country=country, visits=visits, list_of_cities=list_of_cities))
print(f"i have been to {travel_log[2]["country"]} {visits} times\nmy favourite city was {travel_log[2]["list_of_cities"][2]}")