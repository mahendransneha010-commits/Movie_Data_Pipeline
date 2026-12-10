
import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("OMDB_API_KEY")

# OMDb API URL
URL = "https://www.omdbapi.com/"

# Search for Toy Story
params = {
    "t": "Toy Story",
    "y": 1995,
    "apikey": API_KEY
}

response = requests.get(
    URL,
    params=params,
    timeout=15
)

data = response.json()

if data.get("Response") == "True":

    print("Movie found!")

    print("Title:", data.get("Title"))
    print("Year:", data.get("Year"))
    print("IMDb ID:", data.get("imdbID"))
    print("Director:", data.get("Director"))
    print("Plot:", data.get("Plot"))
    print("Box Office:", data.get("BoxOffice"))

else:
    print("Movie not found:", data.get("Error"))
