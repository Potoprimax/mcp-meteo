from mcp.server.fastmcp import FastMCP
import requests
import os

mcp = FastMCP("mon-serveur")

@mcp.tool()
def get_weather(ville: str) -> str:
    """Donne la météo actuelle pour une ville donnée"""

    # Étape 1 : trouver les coordonnées GPS de la ville
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_response = requests.get(geo_url, params={"name": ville, "count": 1})
    geo_data = geo_response.json()

    if not geo_data.get("results"):
        return f"Impossible de trouver la ville '{ville}'."

    lieu = geo_data["results"][0]
    latitude = lieu["latitude"]
    longitude = lieu["longitude"]
    nom_trouve = lieu["name"]

    # Étape 2 : récupérer la météo actuelle
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_response = requests.get(weather_url, params={
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m,weather_code"
    })
    weather_data = weather_response.json()
    current = weather_data["current"]

    temperature = current["temperature_2m"]
    vent = current["wind_speed_10m"]

    return f"Météo à {nom_trouve} : {temperature}°C, vent à {vent} km/h."



if __name__ == "__main__":
    print("Le serveur démarre...")
    port = int(os.environ.get("PORT", 8000))
    mcp.run(transport="streamable-http", host="0.0.0.0", port=port)
