from flask import Flask, render_template, request
import dotenv
import os
import requests
from datetime import datetime

dotenv.load_dotenv()


# codes issus du site
# https://openweathermap.org/api/weather-conditions?collection=reference
WEATHER_IDS = {
    #Orage
    200: "orage avec pluie legere",
    201: "orage avec pluie",
    202: "orage avec pluie forte",
    210: "petit orage",
    211: "orage",
    212: "gros orage",
    221: "orage irrégulier", #pas sur de la traduction pour ragged thunderstorm
    230: "orage avec bruine fine",
    231: "orage avec bruine",
    232: "orage avec grosse bruine",

    #bruine
    300: "legere bruine",
    301: "bruine",
    302: "bruine forte",
    310: "pluie fine legere",
    311: "pluie fine",
    312: "pluie fine forte", # ca a aucun sens mais je comprends
    313: "averses, pluie et bruine",  #ca non plus
    314: "averses forte, pluie et bruine",
    321: "averses",

    #pluie
    500: "pluie legere",
    501: "pluie modérée",
    502: "pluie forte",
    503: "pluie tres forte",
    504: "pluie extreme",
    511: "pluie gelée",
    520: "petite averse",
    521: "averse",
    522: "grosse averse",
    531: "averses irréguliere", # pas non plus sur de la traduction

    # neige
    600: "legerement neigeux",
    601: "neigeux",
    602: "bien neigeux",
    611: "neige fondue", 
    612: "petite averse de grésil", # je suis pas sur du sens 
    613: "averse de gresil",
    615: "pluie legere et neige",
    616: "pluie et neige",
    620: "legre averse de neige",
    621: "averse de neige",
    622: "grosse averse de neige",

    # atmosphere
    701: "brume",
    711: "fumée",
    721: "brume", # meme resultat de traduction que pour le 701 (mist) ici de haze
    731: "tourbillons de sable/poussiere",
    741: "brouillard",
    751: "sable",
    761: "poussiere",
    762: "cendres volcaniques",
    771: "rafales",
    781: "tornade",

    #clair
    800: "ciel dégagé",

    #nuages
    801: "legerement nuageux",
    802: "un peu nuageux",
    803: "nuageux",
    804: "assez nuageux"



}

def weather_id_to_string(id: int) -> str:

    try:
        return WEATHER_IDS[id]
    except KeyError:
        return f"(ERROR: couldn't get the weather ID code {id})"

app = Flask(__name__)

@app.route("/home")
def home():
    return render_template("index.html")

@app.route("/result", methods=["POST"])
def result():
    form_res = request.form 

    town = form_res["town"]

    URL = f"https://api.openweathermap.org/data/2.5/weather?q={town}&units=metric&appid={os.getenv('API_KEY')}"

    response = requests.get(URL)

    data = response.json()

    print(data, flush=True)

    main = data["main"]
    weather = data["weather"][0]
    sys = data["sys"]

    if data["cod"] < 200 or data["cod"] >= 300:
        print("bad request", flush=True) #TODO: changer le msg

    temp = main["temp"]
    min_temp = main["temp_min"]
    max_temp = main["temp_max"]
    feels_like = main["feels_like"]

    desc = weather_id_to_string(weather["id"])

    sunrise = datetime.fromtimestamp(sys["sunrise"]).strftime("%H:%M")
    
    # _ts c'est pour timestamp
    sunset_ts = sys["sunset"]

    return render_template(
        "result.html",
        min_temp=min_temp,
        max_temp=max_temp,
        temp=temp,
        feels_like=feels_like,
        desc=desc,
        sunrise=sunrise,
        sunset_ts=sunset_ts
    )


def main() -> None:

    app.run(debug=True)
