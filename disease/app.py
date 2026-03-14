from flask import Flask, render_template, request
import numpy as np
import joblib

app = Flask(__name__)

# Load model
model = joblib.load("thyroid_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    try:
        age = float(request.form["age"])
        sex = float(request.form["sex"])
        on_thyroxine = float(request.form["on_thyroxine"])
        query_on_thyroxine = float(request.form["query_on_thyroxine"])
        on_antithyroid_medication = float(request.form["on_antithyroid_medication"])
        sick = float(request.form["sick"])
        pregnant = float(request.form["pregnant"])
        thyroid_surgery = float(request.form["thyroid_surgery"])
        I131_treatment = float(request.form["I131_treatment"])
        query_hypothyroid = float(request.form["query_hypothyroid"])
        query_hyperthyroid = float(request.form["query_hyperthyroid"])
        lithium = float(request.form["lithium"])
        goitre = float(request.form["goitre"])
        tumor = float(request.form["tumor"])
        hypopituitary = float(request.form["hypopituitary"])
        psych = float(request.form["psych"])

        TSH = float(request.form["TSH"])
        T3 = float(request.form["T3"])
        TT4 = float(request.form["TT4"])
        T4U = float(request.form["T4U"])
        FTI = float(request.form["FTI"])

        TSH_measured = float(request.form["TSH_measured"])
        T3_measured = float(request.form["T3_measured"])
        TT4_measured = float(request.form["TT4_measured"])
        T4U_measured = float(request.form["T4U_measured"])

        features = [[
            age, sex, on_thyroxine, query_on_thyroxine,
            on_antithyroid_medication, sick, pregnant, thyroid_surgery,
            I131_treatment, query_hypothyroid, query_hyperthyroid,
            lithium, goitre, tumor, hypopituitary, psych,
            TSH, T3, TT4, T4U, FTI,
            TSH_measured, T3_measured, TT4_measured, T4U_measured
        ]]

        prediction = model.predict(features)

        if prediction[0] == 1:
            result = "Patient has Thyroid Disease"
        else:
            result = "Patient does NOT have Thyroid Disease"

        return render_template("index.html", prediction_text=result)

    except:
        return render_template("index.html", prediction_text="Error in input values")

if __name__ == "__main__":
    app.run(debug=True)