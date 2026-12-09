from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import joblib

from pathlib import Path


# =====================================
# INITIALIZATION
# =====================================

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "models" / "headphone_price_model.pkl"
# =====================================
# FIND AND LOAD ENHANCED DATASET
# =====================================

data_folders = [
    BASE_DIR / "data" / "processed",
    BASE_DIR / "data" / "raw"
]

csv_files = []

for folder in data_folders:

    if folder.exists():
        csv_files.extend(folder.glob("*.csv"))


required_columns = {
    'brand_normalized',
    'Form Factor',
    'Connectivity',
    'ip_rating'
}

valid_files = []

for file in csv_files:

    try:
        columns = set(
            pd.read_csv(file, nrows=0).columns.str.strip()
        )

        if required_columns.issubset(columns):
            valid_files.append(file)

    except Exception:
        continue


if not valid_files:

    raise FileNotFoundError(
        "Enhanced headphone dataset not found. "
        "Check your data/raw and data/processed folders."
    )


# Select the dataset with the most columns
DATA_PATH = max(
    valid_files,
    key=lambda f: (
        len(pd.read_csv(f, nrows=0).columns),
        "enhanced" in f.name.lower()
    )
)

df = pd.read_csv(DATA_PATH)

df.columns = df.columns.str.strip()

print("Dataset loaded successfully!")
print("Dataset:", DATA_PATH.name)
print("Dataset Shape:", df.shape)

#DATA_PATH = BASE_DIR / "data" / "processed" / "headphone_300_details_enhanced.csv"


# =====================================
# LOAD TRAINED MODEL
# =====================================

bundle = joblib.load(MODEL_PATH)

model = bundle['model']

feature_cols = bundle['features']

print("Model loaded successfully!")

MODEL_METRICS = {
    'mae': 338.34,
    'rmse': 743.44,
    'r2': 0.6921
}


# =====================================
# LOAD DATASET FOR DROPDOWN OPTIONS
# =====================================

#df = pd.read_csv(DATA_PATH)


def get_options(column):

    values = df[column].dropna().astype(str).unique().tolist()

    return sorted(values, key=str.casefold)


options = {

    'brand': get_options('brand_normalized'),

    'form_factor': get_options('Form Factor'),

    'connectivity': get_options('Connectivity'),

    'ip_rating': get_options('ip_rating')

}


# =====================================
# HOME PAGE
# =====================================

@app.route('/', methods=['GET', 'POST'])
def home():

    prediction = None

    error = None

    if request.method == 'POST':

        try:

            # Collect user inputs

            brand = request.form.get('brand')

            form_factor = request.form.get('form_factor')

            connectivity = request.form.get('connectivity')

            ip_rating = request.form.get('ip_rating') or np.nan

            driver_size = request.form.get('driver_size_mm')

            bluetooth_version = request.form.get('bluetooth_version')

            latency = request.form.get('low_latency_ms')


            # Convert numerical inputs

            driver_size = float(driver_size) if driver_size else np.nan

            bluetooth_version = float(bluetooth_version) if bluetooth_version else np.nan

            latency = float(latency) if latency else np.nan


            # Prepare input features

            input_data = {

                'brand_normalized': brand,

                'Form Factor': form_factor,

                'Connectivity': connectivity,

                'ip_rating': ip_rating,

                'driver_size_mm': driver_size,

                'bluetooth_version': bluetooth_version,

                'low_latency_ms': latency,

                'has_anc': int(request.form.get('has_anc', 0)),

                'has_enc': int(request.form.get('has_enc', 0)),

                'has_sound_isolation': int(
                    request.form.get('has_sound_isolation', 0)
                )

            }


            # Convert inputs into DataFrame

            input_df = pd.DataFrame(

                [input_data],

                columns=feature_cols

            )


            # Predict price

            predicted_price = model.predict(input_df)[0]

            predicted_price = max(0, predicted_price)

            prediction = f"₹{predicted_price:,.0f}"


        except (ValueError, TypeError):

            error = "Please enter valid numerical values."


        except Exception as e:

            error = f"Prediction error: {str(e)}"


    return render_template(

        'index.html',

        prediction=prediction,

        error=error,

        options=options,
        metrics=MODEL_METRICS

    )


# =====================================
# RUN APPLICATION
# =====================================
if __name__ == '__main__':

    app.run(
        host='127.0.0.1',
        port=5000,
        debug=False
    )