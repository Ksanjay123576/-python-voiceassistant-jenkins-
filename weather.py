import requests

API_KEY = "2f79584aea9b81bbe20b2a66fdc56c9b"

def get_weather(city):
    city = city.strip()

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        print("Status Code:", response.status_code)

        data = response.json()
        print("Response:", data)

        if response.status_code == 200:
            temp = data["main"]["temp"]
            condition = data["weather"][0]["description"]
            return f"{temp}°C with {condition}"
        else:
            return data.get("message", "City not found")

    except Exception as e:
        return f"Error: {e}"