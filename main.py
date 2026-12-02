from flask import Flask
import pandas as pd
from flask import render_template

app = Flask("__name__")                     #flask object or website object
stations = pd.read_csv("data_small/stations.txt",skiprows=17)
stations = stations[['STAID' , 'STANAME                                 ']]

@app.route("/")                             #decorator - call the function below it if someone visits <website>/
def home():
    return render_template("home.html", data=stations.to_html())     #display home.html on browser


@app.route("/api/v1/<station>/<date>")      #decorator - call the function below it if someone visits <website>/station/date
def about(station,date):

    filename = "data_small/TG_STAID" +  str(station).zfill(6)  + ".txt"
    df = pd.read_csv(filename, skiprows=20, parse_dates=['    DATE'])
    temperature = df.loc[df['    DATE'] == date.replace('-',''), '   TG'].squeeze()

    return {"station":station, "date":date, "temperature":temperature/10}



if __name__ == "__main__":
    app.run(debug=True)                     #run the flask web server only when this script is executed directly, not when this script is called from somewhere else