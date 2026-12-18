import os
import joblib
import pandas as pd

# ===========================================
# Project Paths
# ===========================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODELS_PATH = os.path.join(BASE_DIR, "models")
DATASET_PATH = os.path.join(BASE_DIR, "dataset", "Training.csv")

# ===========================================
# Load Models
# ===========================================
rf_model = joblib.load(os.path.join(MODELS_PATH, "random_forest.pkl"))
svm_model = joblib.load(os.path.join(MODELS_PATH, "svm.pkl"))
xgb_model = joblib.load(os.path.join(MODELS_PATH, "xgboost.pkl"))
label_encoder = joblib.load(os.path.join(MODELS_PATH, "label_encoder.pkl"))

# ===========================================
# Load Dataset
# ===========================================
df = pd.read_csv(DATASET_PATH)
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

symptom_list = list(df.columns[:-1])

# ===========================================
# Prediction Function
# ===========================================
def predict_disease(selected_symptoms):
    """
    Predict disease using
    Random Forest,
    SVM,
    XGBoost
    and return confidence scores.
    """

    # Create input vector
    input_data = [0] * len(symptom_list)

    for symptom in selected_symptoms:
        if symptom in symptom_list:
            input_data[symptom_list.index(symptom)] = 1

    input_df = pd.DataFrame(
        [input_data],
        columns=symptom_list
    )

    # =======================================
    # Random Forest
    # =======================================

    rf_pred = rf_model.predict(input_df)

    rf_prediction = str(
        label_encoder.inverse_transform(rf_pred)[0]
    )

    if hasattr(rf_model, "predict_proba"):
        rf_confidence = round(
            float(rf_model.predict_proba(input_df).max()) * 100,
            2
        )
    else:
        rf_confidence = 0.0

    # =======================================
    # SVM
    # =======================================

    svm_pred = svm_model.predict(input_df)

    svm_prediction = str(
        label_encoder.inverse_transform(svm_pred)[0]
    )

    if hasattr(svm_model, "predict_proba"):
        svm_confidence = round(
            float(svm_model.predict_proba(input_df).max()) * 100,
            2
        )
    else:
        svm_confidence = 0.0

    # =======================================
    # XGBoost
    # =======================================

    xgb_pred = xgb_model.predict(input_df)

    xgb_prediction = str(
        label_encoder.inverse_transform(xgb_pred)[0]
    )

    if hasattr(xgb_model, "predict_proba"):
        xgb_confidence = round(
            float(xgb_model.predict_proba(input_df).max()) * 100,
            2
        )
    else:
        xgb_confidence = 0.0

    # =======================================
    # Return Results
    # =======================================

    return {

        "Random Forest": rf_prediction,

        "SVM": svm_prediction,

        "XGBoost": xgb_prediction,

        "RF Confidence": rf_confidence,

        "SVM Confidence": svm_confidence,

        "XGB Confidence": xgb_confidence

    }