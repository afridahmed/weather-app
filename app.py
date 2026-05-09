import requests
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("WEATHER_API_KEY")

print("=" * 50)
print("⛅  WEATHER APP  ⛅".center(50))
print("=" * 50)
print()

city = input("🌍 Enter city name: ").strip()

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
response = requests.get(url)
data = response.json()

if data["cod"] == 200:
    print("-" * 50)
    print(f"🌍 {data['name']}, {data['sys']['country']}")
    print(f"🌡️  Temperature  : {data['main']['temp']}°C")
    print(f"🤔 Feels Like   : {data['main']['feels_like']}°C")
    print(f"🌤️  Description  : {data['weather'][0]['description'].title()}")
    print(f"💧 Humidity     : {data['main']['humidity']}%")
    print(f"💨 Wind Speed   : {data['wind']['speed']} km/h")
    print("-" * 50)
else:
    print("\n❌ City not found. Please check the name and try again")