from flask import Flask
from flask import render_template

app = Flask("__name__")                     #flask object or website object

@app.route("/")                             #decorator - call the function below it if someone visits <website>/
def home():
    return render_template("home.html")     #display home.html on browser

@app.route("/api/v1/<station>/<date>")      #decorator - call the function below it if someone visits <website>/station/date
def about(station,date):
    temperature = '23'
    return {"station":station, "date":date, "temperature":temperature}


if __name__ == "__main__":
    app.run(debug=True)                     #run the flask web server only when this script is executed directly, not when this script is called from somewhere else