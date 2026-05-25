from flask import Flask
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():
    df = pd.read_csv("wifi.csv")

    return df.to_html()

app.run(host="0.0.0.0", port=5000)