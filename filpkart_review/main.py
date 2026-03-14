from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load model
model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():

    review = request.form['review']

    review_vector = vectorizer.transform([review])

    prediction = model.predict(review_vector)[0]

    confidence = max(model.predict_proba(review_vector)[0]) * 100

    return render_template(
        "index.html",
        prediction=prediction,
        confidence=round(confidence,2),
        review=review
    )

if __name__ == "__main__":
    app.run(debug=True)