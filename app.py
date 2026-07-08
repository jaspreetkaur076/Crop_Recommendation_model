from flask import Flask, render_template, request
import joblib
import numpy as np
from crop_info import crop_info


# Create Flask application
app = Flask(__name__)


# Load Model and Label Encoder

model = joblib.load("crop_recommendation_model.pkl")

label_encoder = joblib.load("label_encoder.pkl")



# Home Page

@app.route("/")
def home():

    return render_template("index.html")



# Prediction Route

@app.route("/predict", methods=["POST"])
def predict():

    try:

        # Getting input values from HTML form

        nitrogen = float(request.form["Nitrogen"])
        phosphorus = float(request.form["Phosphorus"])
        potassium = float(request.form["Potassium"])

        temperature = float(request.form["Temperature"])
        humidity = float(request.form["Humidity"])

        ph = float(request.form["pH"])
        rainfall = float(request.form["Rainfall"])



        # Creating input array

        input_data = np.array([[

            nitrogen,
            phosphorus,
            potassium,
            temperature,
            humidity,
            ph,
            rainfall

        ]])



        # Model prediction

        prediction_number = model.predict(input_data)[0]



        # Convert encoded value into crop name

        crop_name = label_encoder.inverse_transform(
            [prediction_number]
        )[0]



        # Get crop information

        details = crop_info.get(
            crop_name.lower()
        )



        # Confidence score

        confidence = None


        if hasattr(model, "predict_proba"):

            probability = model.predict_proba(input_data)

            confidence = round(
                np.max(probability) * 100,
                2
            )



        # Show result page

        return render_template(

            "result.html",

            prediction=crop_name.title(),

            details=details,

            confidence=confidence

        )



    except Exception as e:


        return render_template(

            "result.html",

            prediction="Error",

            details=None,

            confidence=None,

            error=str(e)

        )





# Run Flask

if __name__ == "__main__":

    print("Starting Flask Server...")

    app.run(debug=True)