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
def temp_data_for_particular_station_particular_date(station,date):

    filename = "data_small/TG_STAID" +  str(station).zfill(6)  + ".txt"
    df = pd.read_csv(filename, skiprows=20, parse_dates=['    DATE'])
    temperature = df.loc[df['    DATE'] == date.replace('-',''), '   TG'].squeeze()

    return {"station":station, "date":date, "temperature":temperature/10}

@app.route("/api/v1/<station>/")
def all_historical_data_for_particular_station(station):

    filename = "data_small/TG_STAID" +  str(station).zfill(6)  + ".txt"
    df = pd.read_csv(filename, skiprows=20, parse_dates=['    DATE'])

    return df.to_dict(orient='records')

@app.route("/api/v1/<station>/year/<year>/")
def full_year_data_for_a_particular_station(station, year):
    filename = "data_small/TG_STAID" + str(station).zfill(6) + ".txt"
    df = pd.read_csv(filename, skiprows=20)
    df['    DATE'] = df['    DATE'].astype(str)
    df = df.loc[(df['    DATE'] >= str(year)+'0101') & (df['    DATE'] < str(int(year)+1)+'0101') ]
    return df.to_dict(orient='records')


if __name__ == "__main__":
    app.run(debug=True)                     #run the flask web server only when this script is executed directly, not when this script is called from somewhere else