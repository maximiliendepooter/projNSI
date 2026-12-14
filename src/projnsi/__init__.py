from os import getenv
import deepl
import requests
from flask import Flask, render_template, request, redirect, url_for, make_response
from dotenv import load_dotenv
from datetime import datetime

from . import helpers

#initialise les variables d'environnement .env 
load_dotenv()

deepl_client = deepl.DeepLClient(getenv('DEEPL_KEY'))

app = Flask(__name__)

@app.route("/home")
def home():
    """
        Retourne le template de la page index.html
        à l'URL /home
    """
    return render_template("index.html")

@app.route("/error-<err_code>-<msg>/<lang>")
def error(err_code, msg, lang):
    """
        retourne le template de la page 
        avec le message d'erreur en cas d'echec de la requete à l'API openweathermap

        la fonction prend donc le code d'erreur, le message et la langue pour traduire
    """

    error = "Error"

    error = deepl_client.translate_text(error, "EN", lang) if lang != "EN" else error

    msg = deepl_client.translate_text(msg, "EN", lang) if lang != "EN" else msg

    return render_template("error.html", error=error, code=err_code, msg=msg)


@app.route("/result_style.css")
def result_css():
    """ 
        Genere l'URL pour que les fichier result.html puissent acceder au fichier css,
        car un fichier css pour 3 fichiers html c'est moins gros et plus facile
        pour les changements dans le futur
    """

    resp = make_response(render_template("result/style.css"))
    resp.headers['Content-type'] = 'text/css'
    return resp

@app.route("/result_bg.css")
def bg_css():
    """ 
        Genere l'URL pour que tout les fichiers puissent acceder a result/bg.css, 
        qui s'occupe du fond d'ecran animé, moins d'espace, plus facile a modifier,
        ca c'est benef
    """
    resp = make_response(render_template("result/bg.css"))
    resp.headers['Content-type'] = 'text/css'
    return resp   

@app.route("/style.css")
def css():
    """
        Similaire à result_css() sauf que l'URL retournée n'est utilisée
        que par index.html
    """

    resp = make_response(render_template("style.css"))
    resp.headers['Content-type'] = 'text/css'
    return resp



@app.route("/result", methods=["POST"])
def result():
    """
        QUand le formulaire de /home est complete, on est envoyé ici 
        ou la requete a l'API openweathermap va etre faite, ainsi que
        la gestion d'erreur et de langue
    """


    town, language = helpers.get_form_data(request.form)

    
    data = helpers.get_OWMApi_data(town)

    #gestion d'erreur
    if int(data["cod"]) < 200 or int(data["cod"]) >= 300:
        return redirect(url_for("error", err_code=data["cod"], msg=data["message"], lang=language))


    #on recupere dans un dictionnaire toute les données necessaires pour l'application
    infos = helpers.get_weather_info_dict(deepl_client, data, language)



    #on choisit le bon fichier html a rendre en fonction de la langue 
    result_file = f"result/result-{language}.html"

    return render_template(
        result_file,
        town=town,
        min_temp= infos["min_temp"],
        max_temp= infos["max_temp"],
        temp= infos["temp"],
        feels_like= infos["feels_like"],
        desc= infos["desc"],
        sunrise_ts= infos["sunrise_ts"],
        sunset_ts= infos["sunset_ts"],
        weather_img= infos["weather_img"],
        wind_speed= infos["wind_speed"],
        wind_direction= helpers.get_wind_dir_from_deg(infos["wind_degs"], language)
    )

def main() -> None:
    app.run(debug=True)
