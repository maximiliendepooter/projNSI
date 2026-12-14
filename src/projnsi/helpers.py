from os import getenv
import deepl
import requests


def get_weather_info_dict(deepl_client, data, language):
    """
        Cette fonction est appelée une fois qu'on a recu les données de
        la requete API si elle a reussit,
        elle formatte les données utlisées par la page /result
        et les retourne sous forme de dictionnaire
    """

    main = data["main"]
    weather = data["weather"][0]
    sys = data["sys"]
    wind = data["wind"]

    return {

	    "temp": main["temp"],
	    "min_temp": main["temp_min"],
	    "max_temp": main["temp_max"],
	    "feels_like": main["feels_like"],

	    "desc": translate_desc(deepl_client, weather["description"], language),

	    "weather_img": make_weather__icon_img_url(weather["icon"]),

	    "wind_speed": wind["speed"],
	    "wind_degs": wind["deg"],

	    # _ts c'est pour timestamp
	    "sunset_ts": sys["sunset"],
	    "sunrise_ts": sys["sunrise"],

    }


def translate_desc(deepl_client, desc, language):
    return deepl_client.translate_text(
        desc, "EN", language
    ) if language != "EN" else desc 



def get_form_data(form):

    """
        prend en parametre le formulaire complete dans /home obtenu dans result()
        et en extrait les informations (pas de verification car les erreurs possibles
        sont detectées en local dans /home)
    """
    
    town = form["town"]
    language = form["lang"]
    return (town, language)


def get_OWMApi_data(town):

    """
        Effectue la requete a l'API openweathermap et retourne les données data
        (la gestion d'erreur se fait apres l'appel de la fonction)
    """

    OWM_URL = f"https://api.openweathermap.org/data/2.5/weather?q={town}&units=metric&appid={getenv('OWM_KEY')}"

    response = requests.get(OWM_URL)

    data =  response.json()

    return data


def make_weather__icon_img_url(icon):
    """
        Prend le code d'icon fourni par la reponse à la requete
        openweathermap et retourne sous forme de str l'URL associée
    """
    
    return f"http://openweathermap.org/img/w/{icon}.png"


def get_wind_dir_from_deg(deg: int, language) -> str:
    """
        Prend la direction du vent en degrés, puis la convertit en chaine 
        de caractere l'exprimant en fonction de la langue
    """

    num_dirs = 8

    # la distace entre chaque diretions
    sector_size =360//num_dirs # 8 est le nombre de directions possibles 

    if language == "FR":
        dirs = ["N-S", "NE-SO", "E-O", "SE-NO", "S-N", "SO-NE", "O-E", "NO-SE"]
    elif language == "EN" or language == "DE":
        dirs = ["N-S", "NE-SW", "E-W", "SE-NO", "S-N", "SW-NE", "W-E", "NW-SE"]
    else:
        # c'est pas censé arriver car la variable language vient du formulaire
        # de /home ou il n'est pas possibl ede changer cette valeur
        return "(ERROR invalid language provided)" 


    index = round(deg / sector_size) % num_dirs

    return dirs[index]

    