import requests 

def get_weather():
    print("-- Basic Weather App --")
    
API_KEY = "77249d780ceffcb9a0281b11ff1808fa"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

city = input("Enter city name : ")

params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric"
}

try:
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()

        print("\n Weather Details")
        print("city:", data["name"])
        print("Temperature:", data["main"]["temp"],"C")
        print("Humidity:", data["main"]["humidity"],"%")
        print("conditions:", data["weather"][0]["description"])

    elif response.status_code == 404:
        print(f"City or ZIP code not found. Please check your spelling.")

    else:
        print("Status code:", response.status_code)
        print("response.text")

except requests.exceptions.ConnectionError: 
    print("Network error. Please check your internet connection.")

if __name__ == "__main_=_":
    get_weather()