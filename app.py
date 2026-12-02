from flask import Flask,render_template,url_for
app = Flask(__name__)

bene bene

@app.route("/Dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/History")
def history():
    return render_template("templates/history.html")

@app.route("/Index")
def index():
    return render_template("templates/index.html")

@app.route("/InsertForecast")
def insertforecast():
    return render_template("templates/insert-forecast.html")

@app.route("/LoginErrore")
def loginerrore():
    return render_template("templates/login-errore.html")

@app.route("/Login")
def login():
    return render_template("templates/login.html")

@app.route("/Menu")
def menu():
    return render_template("templates/menu.html")

@app.route("/PublicForecasts")
def publicforecasts():
    return render_template("templates/public-forecasts.html")

@app.route("/Ranking")
def ranking():
    return render_template("templates/ranking.html")

@app.route("/Resources")
def resources():
    return render_template("templates/resources.html")

@app.route("/WeatherSources")
def weathersources():
    return render_template("templates/weather-sources.html")

if __name__ == "__main__":
    app.run(debug=True)