import requests
from datetime import datetime
from config import API_KEY, BASE_URL

def get_weather(city):
    try:
        response = requests.get(
            BASE_URL,
            params={
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            },
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        return {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temp": round(data["main"]["temp"]),
            "feels": round(data["main"]["feels_like"]),
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "visibility": data["visibility"] / 1000,
            "wind": data["wind"]["speed"],
            "description": data["weather"][0]["description"].title(),
            "icon": data["weather"][0]["icon"],
            "sunrise": datetime.fromtimestamp(
                data["sys"]["sunrise"]
            ).strftime("%I:%M %p"),
            "sunset": datetime.fromtimestamp(
                data["sys"]["sunset"]
            ).strftime("%I:%M %p")
        }

    except:
        return None