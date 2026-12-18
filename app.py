from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    Response,
    send_file,
    flash
)

import os
import sqlite3
import pandas as pd
import csv
import io

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

# ===========================================
# Import Utility Files
# ===========================================

from utils.predictor import predict_disease
from utils.doctor import get_doctor
from utils.precautions import get_precautions

from utils.database import (
    create_database,
    save_prediction,
    get_history,
    get_total_users,
    get_today_predictions,
    get_most_predicted_disease,
    get_disease_distribution,
    get_model_counts
)

from utils.report import generate_report, create_pdf

from data.disease_data import DISEASE_INFO

# ===========================================
# Flask App
# ===========================================

app = Flask(__name__)
app.secret_key = "AI_Diagnosis_System_2026"

# ===========================================
# Project Paths
# ===========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_PATH = os.path.join(
    BASE_DIR,
    "database",
    "diagnosis.db"
)

DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "Training.csv"
)

# ===========================================
# Load Dataset
# ===========================================

df = pd.read_csv(DATASET_PATH)

df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

symptom_list = list(df.columns[:-1])

print("Total Symptoms :", len(symptom_list))

# ===========================================
# Create Database
# ===========================================

create_database()

print("Database Ready!")

# ===========================================
# Home Page
# ===========================================

@app.route("/")
def home():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template(
        "index.html",
        symptoms=symptom_list,
        fullname=session["fullname"]
    )

# ===========================================
# Prediction
# ===========================================

@app.route("/predict", methods=["POST"])
def predict():

    if "user_id" not in session:
        return redirect(url_for("login"))

    selected_symptoms = request.form.getlist("symptoms")

    if len(selected_symptoms) == 0:
        flash("Please select at least one symptom before predicting.")
        return redirect(url_for("home"))

    # AI Prediction
    predictions = predict_disease(selected_symptoms)

    rf_prediction = predictions["Random Forest"]
    svm_prediction = predictions["SVM"]
    xgb_prediction = predictions["XGBoost"]

    rf_confidence = predictions["RF Confidence"]
    svm_confidence = predictions["SVM Confidence"]
    xgb_confidence = predictions["XGB Confidence"]

    # Doctor Recommendation
    doctor = get_doctor(rf_prediction)

    # Precautions
    precautions = get_precautions(rf_prediction)

    # Format Symptoms
    formatted_symptoms = ", ".join(
        symptom.replace("_", " ").title()
        for symptom in selected_symptoms
    )

    # Save Prediction
    save_prediction(
        formatted_symptoms,
        rf_prediction,
        svm_prediction,
        xgb_prediction
    )

    # Store Last Prediction
    session["last_prediction"] = {
        "symptoms": selected_symptoms,
        "rf_prediction": str(rf_prediction),
        "svm_prediction": str(svm_prediction),
        "xgb_prediction": str(xgb_prediction),
        "rf_confidence": float(rf_confidence),
        "svm_confidence": float(svm_confidence),
        "xgb_confidence": float(xgb_confidence),
        "doctor": str(doctor),
        "precautions": precautions
    }

    print("RF Prediction =", repr(rf_prediction))

    return render_template(
        "result.html",
        rf_prediction=rf_prediction,
        svm_prediction=svm_prediction,
        xgb_prediction=xgb_prediction,
        rf_confidence=rf_confidence,
        svm_confidence=svm_confidence,
        xgb_confidence=xgb_confidence,
        doctor=doctor,
        precautions=precautions,
        selected_symptoms=selected_symptoms
    )

# ===========================================
# Register
# ===========================================
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]

        hashed_password = generate_password_hash(password)

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )

        user = cursor.fetchone()

        if user:
            conn.close()
            return "Email already registered!"

        cursor.execute(
            """
            INSERT INTO users
            (fullname, email, password)
            VALUES (?, ?, ?)
            """,
            (
                fullname,
                email,
                hashed_password
            )
        )

        conn.commit()
        conn.close()

        return redirect(url_for("login"))

    return render_template("register.html")


# ===========================================
# Login
# ===========================================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT id, fullname, email, password
            FROM users
            WHERE email=?
            """,
            (email,)
        )

        user = cursor.fetchone()

        conn.close()

        if user and check_password_hash(user[3], password):

            session["user_id"] = user[0]
            session["fullname"] = user[1]
            session["email"] = user[2]

            return redirect(url_for("home"))

        return "Invalid Email or Password!"

    return render_template("login.html")


# ===========================================
# Logout
# ===========================================
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))

# ===========================================
# Prediction History
# ===========================================
@app.route("/history")
def history():

    if "user_id" not in session:
        return redirect(url_for("login"))

    history_data = get_history()

    return render_template(
        "history.html",
        history=history_data
    )


# ===========================================
# Export History as CSV
# ===========================================
@app.route("/export_csv")
def export_csv():

    if "user_id" not in session:
        return redirect(url_for("login"))

    history = get_history()

    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "ID",
        "Symptoms",
        "Random Forest",
        "SVM",
        "XGBoost",
        "Date"
    ])

    for row in history:
        writer.writerow(row)

    output.seek(0)

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=prediction_history.csv"
        }
    )


# ===========================================
# Download PDF Report
# ===========================================
@app.route("/download_pdf")
def download_pdf():

    if "user_id" not in session:
        return redirect(url_for("login"))

    data = session.get("last_prediction")

    if not data:
        return "No prediction available."

       # Get disease information from disease_data.py
    disease_info = DISEASE_INFO.get(
        data["rf_prediction"],
        {}
    )

    pdf_path = create_pdf(

        fullname=session["fullname"],

        symptoms=data["symptoms"],

        rf_prediction=data["rf_prediction"],
        svm_prediction=data["svm_prediction"],
        xgb_prediction=data["xgb_prediction"],

        rf_confidence=data["rf_confidence"],
        svm_confidence=data["svm_confidence"],
        xgb_confidence=data["xgb_confidence"],

        doctor=data["doctor"],

        precautions=data["precautions"],

        description=disease_info.get(
            "description",
            "No description available."
        ),

        causes=disease_info.get(
            "causes",
            []
        ),

        foods_to_eat=disease_info.get(
            "foods_to_eat",
            []
        ),

        foods_to_avoid=disease_info.get(
            "foods_to_avoid",
            []
        ),

        treatment=disease_info.get(
            "treatment",
            []
        ),

        prevention=disease_info.get(
            "prevention",
            []
        ),

        risk_level=disease_info.get(
            "risk_level",
            "Unknown"
        ),

        when_to_consult=disease_info.get(
            "when_to_consult_doctor",
            "Consult a qualified doctor."
        )

    )

    return send_file(
        pdf_path,
        as_attachment=True,
        download_name=f"{session['fullname'].replace(' ', '_')}_Diagnosis_Report.pdf"
    )

# ===========================================
# Dashboard
# ===========================================
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    history = get_history()

    # Disease Distribution
    distribution = get_disease_distribution()

    disease_labels = [row[0] for row in distribution]
    disease_values = [row[1] for row in distribution]

    return render_template(
        "dashboard.html",

        history=history[:5],

        total_predictions=len(history),

        total_users=get_total_users(),

        today_predictions=get_today_predictions(),

        most_predicted=get_most_predicted_disease(),

        disease_labels=disease_labels,

        disease_values=disease_values,

        model_counts=get_model_counts()
    )

# ===========================================
# Disease Details
# ===========================================
@app.route("/disease/<path:disease_name>")
def disease_details(disease_name):

    if "user_id" not in session:
        return redirect(url_for("login"))

    # Remove leading/trailing spaces
    disease_name = disease_name.strip()

    # Try exact match
    disease = DISEASE_INFO.get(disease_name)

    # If not found, try case-insensitive lookup
    if disease is None:
        for key, value in DISEASE_INFO.items():
            if key.strip().lower() == disease_name.lower():
                disease = value
                disease_name = key
                break

    if disease is None:
        return render_template(
            "error.html",
            message=f"Disease '{disease_name}' not found."
        )

    return render_template(
        "disease_details.html",
        disease_name=disease_name,
        disease=disease
    )


# ===========================================
# Error Handlers
# ===========================================
@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404

# ===========================================
# Run Flask App
# ===========================================
if __name__ == "__main__":
    app.run(debug=True)