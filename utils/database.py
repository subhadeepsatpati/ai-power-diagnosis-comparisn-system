import sqlite3
import os

# ===========================================
# Database Path
# ===========================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATABASE_DIR = os.path.join(BASE_DIR, "database")
DATABASE_PATH = os.path.join(DATABASE_DIR, "diagnosis.db")

# Create database folder if it doesn't exist
os.makedirs(DATABASE_DIR, exist_ok=True)


# ===========================================
# Create Database
# ===========================================

def create_database():

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    # ===========================================
    # Diagnosis History Table
    # ===========================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS diagnosis_history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            symptoms TEXT,

            random_forest TEXT,

            svm TEXT,

            xgboost TEXT,

            prediction_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    # ===========================================
    # Users Table
    # ===========================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            fullname TEXT NOT NULL,

            email TEXT UNIQUE NOT NULL,

            password TEXT NOT NULL

        )
    """)

    conn.commit()
    conn.close()

    print("Database Ready!")


# ===========================================
# Save Prediction
# ===========================================

def save_prediction(
        symptoms,
        rf_prediction,
        svm_prediction,
        xgb_prediction):

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("""

        INSERT INTO diagnosis_history
        (
            symptoms,
            random_forest,
            svm,
            xgboost
        )

        VALUES (?, ?, ?, ?)

    """,
    (
        symptoms,
        rf_prediction,
        svm_prediction,
        xgb_prediction
    ))

    conn.commit()
    conn.close()


# ===========================================
# Get History
# ===========================================

def get_history():

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("""

        SELECT *

        FROM diagnosis_history

        ORDER BY prediction_time DESC

    """)

    rows = cursor.fetchall()

    conn.close()

    return rows

# ===========================================
# Total Users
# ===========================================

def get_total_users():

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users")

    total = cursor.fetchone()[0]

    conn.close()

    return total


# ===========================================
# Today's Predictions
# ===========================================

def get_today_predictions():

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM diagnosis_history
        WHERE DATE(prediction_time)=DATE('now')
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total


# ===========================================
# Most Predicted Disease
# ===========================================

def get_most_predicted_disease():

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT random_forest,
               COUNT(*)
        FROM diagnosis_history
        GROUP BY random_forest
        ORDER BY COUNT(*) DESC
        LIMIT 1
    """)

    row = cursor.fetchone()

    conn.close()

    if row:
        return row[0]

    return "No Data"

# ===========================================
# Disease Distribution
# ===========================================

def get_disease_distribution():

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT random_forest,
               COUNT(*)
        FROM diagnosis_history
        GROUP BY random_forest
    """)

    data = cursor.fetchall()

    conn.close()

    return data

# ===========================================
# Model Prediction Count
# ===========================================

def get_model_counts():

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(random_forest) FROM diagnosis_history")
    rf = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(svm) FROM diagnosis_history")
    svm = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(xgboost) FROM diagnosis_history")
    xgb = cursor.fetchone()[0]

    conn.close()

    return rf, svm, xgb