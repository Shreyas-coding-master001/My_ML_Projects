import pandas as pd
import pickle
from flask import *

artifacts = None
with open("main.py", "rb") as f:
    artifacts = pickle.load(f)

model = artifacts["model"]
columns = artifacts["columns"]

app = Flask(__name__)

@app.route("/", methods = ["GET", "POST"])
def home():
    if request.method == "POST":
        age = int(request.form["age"])
        bmi= float(request.form["bmi"])
        children= int(request.form["children"])
        sex= request.form["sex"].strip().lower() in ["male", "boy", "gen's"]
        smoker= request.form["smoker"].strip().lower() == "yes" 
        region= request.form["region"].strip().lower()

        if region == "northeast":
            result = model.predict([[age, bmi, sex, children, smoker, 1,0,0,0]])
        elif region == "northwest":
            result = model.predict([[age, bmi, sex, children, smoker, 0,1,0,0]])
        elif region == "southeast":
            result = model.predict([[age, bmi, sex, children, smoker, 0,0,1,0]])
        else:
            result = model.predict([[age, bmi, children, sex, smoker, 0,0,0,1]])

        return render_template(
            "index.html", prediction_text=f"Estimated Charges: {result[0]:.2f} Rs"
        )
    else:
        return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
