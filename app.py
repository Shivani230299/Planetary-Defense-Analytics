# Import Streamlit for building the web application
import streamlit as st

# Import Pandas for handling user input data
import pandas as pd

# Import Joblib for loading the saved machine learning pipelines
import joblib
# Configure the Streamlit application page
st.set_page_config(
    page_title="Planetary Defense Analytics",
    page_icon="🪐",
    layout="wide"
)
# Import Path to handle project file paths
from pathlib import Path

# Get the project directory
BASE_DIR = Path(__file__).resolve().parent

# Load the saved PHA classification pipeline
classification_model = joblib.load(
    BASE_DIR / "models" / "classification" / "best_pha_classification_model.pkl"
)

# Load the saved asteroid diameter regression pipeline
regression_model = joblib.load(
    BASE_DIR / "models" / "regression" / "best_gb_pipeline.pkl"
)
# Create a sidebar menu to select the machine learning task
st.sidebar.header("Select Prediction")

prediction_type = st.sidebar.radio(
    "Choose a task:",
    ["PHA Classification", "Asteroid Diameter Regression"]
)

# Display input fields when PHA Classification is selected
if prediction_type == "PHA Classification":

    # Display the classification section heading
    st.header("PHA Classification")

    # Collect the five selected features used during model training
    e = st.number_input("Eccentricity (e)", min_value=0.0, max_value=0.9999, value=0.1)
    H = st.number_input("Absolute Magnitude (H)", value=20.0)
    n = st.number_input("Mean Motion (n)", min_value=0.0, value=0.2)
    a = st.number_input("Semi-major Axis (a)", min_value=0.0, value=2.0)
    per_y = st.number_input("Orbital Period (per_y)", min_value=0.0, value=3.0)

# Display input fields when Asteroid Diameter Regression is selected
elif prediction_type == "Asteroid Diameter Regression":

    # Display the regression section heading
    st.header("Asteroid Diameter Regression")

    # Collect the thirteen selected features used during model training
    H = st.number_input("Absolute Magnitude (H)", value=20.0)
    albedo = st.number_input("Albedo", min_value=0.0, max_value=1.0, value=0.15)
    e = st.number_input("Eccentricity (e)", min_value=0.0, max_value=0.9999, value=0.1)
    a = st.number_input("Semi-major Axis (a)", min_value=0.0, value=2.0)
    q = st.number_input("Perihelion Distance (q)", min_value=0.0, value=1.8)
    i = st.number_input("Inclination (i)", min_value=0.0, max_value=180.0, value=10.0)
    om = st.number_input("Longitude of Ascending Node (om)", min_value=0.0, max_value=360.0, value=80.0)
    w = st.number_input("Argument of Perihelion (w)", min_value=0.0, max_value=360.0, value=150.0)
    ma = st.number_input("Mean Anomaly (ma)", min_value=0.0, max_value=360.0, value=120.0)
    ad = st.number_input("Aphelion Distance (ad)", min_value=0.0, value=3.0)
    n = st.number_input("Mean Motion (n)", min_value=0.0, value=0.2)
    per = st.number_input("Orbital Period (per)", min_value=0.0, value=3.0)
    moid = st.number_input("Minimum Orbit Intersection Distance (moid)", min_value=0.0, value=0.05)


# Display the prediction button
if st.button("Predict"):

    # Perform PHA classification
    if prediction_type == "PHA Classification":

        # Arrange classification inputs in the training feature order
        input_data = pd.DataFrame([{
            "e": e,
            "H": H,
            "n": n,
            "a": a,
            "per_y": per_y
        }])

        # Predict the asteroid's PHA status
        prediction = classification_model.predict(input_data)[0]

        # Convert the prediction into a consistent label
        predicted_label = str(prediction).strip().upper()

        # Display the predicted asteroid status
        if predicted_label in ["Y", "1"]:
            st.success("Prediction: Potentially Hazardous Asteroid")

        elif predicted_label in ["N", "0"]:
            st.info("Prediction: Non-Hazardous Asteroid")

        else:
            st.write(f"Model output: {prediction}")

    # Perform asteroid diameter regression
    elif prediction_type == "Asteroid Diameter Regression":

        # Arrange regression inputs in the training feature order
        input_data = pd.DataFrame([{
            "H": H,
            "albedo": albedo,
            "e": e,
            "a": a,
            "q": q,
            "i": i,
            "om": om,
            "w": w,
            "ma": ma,
            "ad": ad,
            "n": n,
            "per": per,
            "moid": moid
        }])

        # Predict the asteroid's diameter
        predicted_diameter = regression_model.predict(input_data)[0]

        # Display the predicted asteroid diameter
        st.write(
            f"Predicted Asteroid Diameter: {predicted_diameter:.4f} km"
        )
