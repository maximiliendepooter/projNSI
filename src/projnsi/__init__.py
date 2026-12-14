import deepl
from flask import Flask, render_template, request, redirect, url_for, make_response
import requests

from dotenv import load_dotenv
from os import getenv

from datetime import datetime

from . import helpers

load_dotenv()

deepl_client = deepl.DeepLClient(getenv('DEEPL_KEY'))

app = Flask(__name__)

@app.route("/home")
def home():
    return render_template("index.html")

@app.route("/error-<err_code>-<msg>/<lang>")
def error(err_code, msg, lang):

    error = "Error"

    error = deepl_client.translate_text(error, "EN", lang) if lang != "EN" else error

    msg = deepl_client.translate_text(msg, "EN", lang) if lang != "EN" else msg

    return render_template("error.html", error=error, code=err_code, msg=msg)


@app.route("/style.css")
def result_css():
    resp = make_response(render_template("result/style.css"))
    resp.headers['Content-type'] = 'text/css'
    return resp

def get_form_data(form):

	town = form["town"]
	language = form["lang"]
	return (town, language)


def get_OWMApi_data(town):

    OWM_URL = f"https://api.openweathermap.org/data/2.5/weather?q={town}&units=metric&appid={getenv('OWN_KEY')}"

    response = requests.get(OWM_URL)

    data =  response.json()

    return data

def make_weather__icon_img_url(icon):
	return f"http://openweathermap.org/img/w/{icon}.png"

def get_weather_info_dict(data, language):
    main = data["main"]
    weather = data["weather"][0]
    sys = data["sys"]
    wind = data["wind"]

    return {

	    "temp": main["temp"]
	    "min_temp": main["temp_min"]
	    "max_temp": main["temp_max"]
	    "feels_like": main["feels_like"]

	    "desc": translate_desc(weather["description"], language)

	    "weather_img": make_weather__icon_img_url(weather["icon"])

	    "wind_speed": wind["speed"]
	    "wind_degs": wind["deg"]

	    # _ts c'est pour timestamp
	    "sunset_ts": sys["sunset"]
	    "sunrise_ts": sys["sunrise"]

    }


def translate_desc(desc, language):
    return deepl_client.translate_text(
        desc, "EN", language
    ) if language != "EN" else desc 


@app.route("/result", methods=["POST"])
def result():


    town, language = get_form_data(request.form)

    data = get_OWMApi_data(town)

    if int(data["cod"]) < 200 or int(data["cod"]) >= 300:
        return redirect(url_for("error", err_code=data["cod"], msg=data["message"], lang=language))


    infos = get_weather_info_dict(data, language)



    result_file = f"result/result-{language}.html"

    return render_template(
        result_file,
        town=town,
        min_temp=infos["min_temp"],
        max_temp=infos["max_temp"],
        temp=infos["temp"],
        feels_like=infos["feels_like"],
        desc=infos["desc"],
        sunrise_ts=infos["sunrise_ts"],
        sunset_ts=infos["sunset_ts"],
        weather_img=infos["weather_img"],
        wind_speed=infos["wind_speed"],
        wind_direction=helpers.get_wind_dir_from_deg(infos[wind_degs])
    )

def main() -> None:
    app.run(debug=True)
