import requests

API_KEY = "1149fe2fed42ed17ffa2b3227fd480ae"


def get_weather(city):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    data = requests.get(url).json()

    temp = data["main"]["temp"]

    desc = data["weather"][0]["description"]

    return (
        f"The weather in {city} is {desc} "
        f"with temperature {temp} degree Celsius."
    )