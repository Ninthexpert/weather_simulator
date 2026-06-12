import requests
import csv
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime

url = "https://api.open-meteo.com/v1/forecast?latitude=37.77&longitude=-122.42&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m&timezone=auto"

response = requests.get(url)
data = response.json()

history = []
reading_number = 1
total_temperature = 0
total_humidity = 0
total_wind_speed = 0

times = data["hourly"]["time"]
temps = data["hourly"]["temperature_2m"]
humidity = data["hourly"]["relative_humidity_2m"]
wind = data["hourly"]["wind_speed_10m"]

for i in range(len(temps)):
    reading = {
        "time": times[i],
        "temperature": temps[i],
        "humidity": humidity[i],
        "wind_speed": wind[i]
    }
    history.append(reading)

with open("weather_data.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "time",
        "temperature",
        "humidity",
        "wind_speed"
    ])

    for reading in history:
        writer.writerow([
            reading["time"],
            reading["temperature"],
            reading["humidity"],
            reading["wind_speed"]
        ])

def temperature_status(reading):
    if(reading["temperature"] < 32):
        print("low temperature warning")

    elif(reading["temperature"] > 95):
        print("high temperature warning")

    else:
        print("temperature is ok")

def humidity_status(reading):
    if(reading["humidity"] < 20):
        print("low humidity warning")

    elif(reading["humidity"] > 80):
        print("high humidity warning")

    else:
        print("humidity is ok")

def wind_speed_status(reading):
    if(reading["wind_speed"] < 5):
        print("low wind warning")

    elif(reading["wind_speed"] > 20):
        print("high wind warning")

    else:
        print("wind speed is ok")

def find_extremes():
    highest_temp = history[0]["temperature"]
    lowest_temp = history[0]["temperature"]
    for reading in history:
        if(reading["temperature"] > highest_temp):
            highest_temp = reading["temperature"]

        if(reading["temperature"] < lowest_temp):
            lowest_temp = reading["temperature"]

    print("The highest temperature is:", highest_temp)
    print("The lowest temperature is:", lowest_temp)

for reading in history:
    #print(f"\nReading {reading_number}")
    total_temperature += reading["temperature"]
    total_humidity += reading["humidity"]
    total_wind_speed += reading["wind_speed"]
    #print(f"Temperature: {reading['temperature']}")
    #print(f"Humidity: {reading['humidity']}")
    #print(f"Wind Speed: {reading['wind_speed']}")
    #temperature_status(reading)
    #humidity_status(reading)
    #wind_speed_status(reading)
    #print("----------------")
    reading_number += 1
find_extremes()
print("the average temperature is", total_temperature/len(history))
print("the average humidity is", total_humidity/len(history))
print("the average wind speed is", total_wind_speed/len(history))

time_objects = [datetime.fromisoformat(r["time"]) for r in history]

temperatures = [r["temperature"] for r in history]
humidities = [r["humidity"] for r in history]
wind_speeds = [r["wind_speed"] for r in history]
plt.figure()

plt.plot(time_objects, temperatures)

plt.title("Temperature Over Time")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")

plt.gca().xaxis.set_major_locator(mdates.DayLocator())
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))

plt.gcf().autofmt_xdate()

plt.tight_layout()
plt.show()

plt.figure()

plt.plot(time_objects, humidities)

plt.title("Humidity Over Time")
plt.xlabel("Date")
plt.ylabel("Humidity (%)")

plt.gca().xaxis.set_major_locator(mdates.DayLocator())
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))

plt.gcf().autofmt_xdate()

plt.tight_layout()
plt.show()

plt.figure()

plt.plot(time_objects, wind_speeds)

plt.title("Wind Speed Over Time")
plt.xlabel("Date")
plt.ylabel("Wind Speed (km/h)")

plt.gca().xaxis.set_major_locator(mdates.DayLocator())
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))

plt.gcf().autofmt_xdate()

plt.tight_layout()
plt.show()

fig, axs = plt.subplots(3, 1, figsize=(12, 10), sharex=True)

axs[0].plot(time_objects, temperatures)
axs[0].set_title("Temperature Over Time")
axs[0].set_ylabel("Temperature")

axs[1].plot(time_objects, humidities)
axs[1].set_title("Humidity Over Time")
axs[1].set_ylabel("Humidity (%)")

axs[2].plot(time_objects, wind_speeds)
axs[2].set_title("Wind Speed Over Time")
axs[2].set_ylabel("Wind Speed")

axs[2].xaxis.set_major_locator(mdates.DayLocator())
axs[2].xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))

plt.gcf().autofmt_xdate()

plt.tight_layout()
plt.show()