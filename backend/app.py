from fastapi import FastAPI
import requests
import os

app = FastAPI()

LAT = os.getenv("LAT", "40.4168")  # Latitud de Madrid
LON = os.getenv("LON", "-3.7038")  # Longitud de Madrid

@app.get("/weather")
def get_weather():
    url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&current_weather=true"
    response = requests.get(url)
    return response.json()
