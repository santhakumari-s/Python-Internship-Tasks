
import requests
import matplotlib.pyplot as plt


api_key = "a545a7cc93c28c3585ef3377191f51bc"

city = "Chennai"

url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"

response = requests.get(url)

data = response.json()

dates = []
temperatures = []

for item in data["list"][:8]:
    dates.append(item["dt_txt"])
    temperatures.append(item["main"]["temp"])

# Create graph
plt.figure(figsize=(10,5))
plt.plot(dates, temperatures, marker='o')

plt.title(f"Temperature Forecast for {city}")
plt.xlabel("Date & Time")
plt.ylabel("Temperature °C")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()