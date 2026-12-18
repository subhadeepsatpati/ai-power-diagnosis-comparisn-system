import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.pipeline import Pipeline

from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from xgboost import XGBClassifier

from sklearn.metrics import accuracy_score


# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("dataset/Training.csv")

# Remove duplicate rows
df = df.drop_duplicates()

# Features and Target
X = df.drop("prognosis", axis=1)
y = df["prognosis"]

# Encode disease labels
encoder = LabelEncoder()
y = encoder.fit_transform(y)

# Save Label Encoder
os.makedirs("models", exist_ok=True)
joblib.dump(encoder, "models/label_encoder.pkl")

# Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# -----------------------------
# Random Forest
# -----------------------------
rf = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

rf.fit(X_train, y_train)

rf_pred = rf.predict(X_test)

print("Random Forest Accuracy:",
      accuracy_score(y_test, rf_pred))

joblib.dump(rf, "models/random_forest.pkl")

# -----------------------------
# SVM Pipeline
# -----------------------------
svm = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", SVC(
        kernel="rbf",
        probability=True,
        random_state=42
    ))
])

svm.fit(X_train, y_train)

svm_pred = svm.predict(X_test)

print("SVM Accuracy:",
      accuracy_score(y_test, svm_pred))

joblib.dump(svm, "models/svm.pkl")

# -----------------------------
# XGBoost
# -----------------------------
xgb = XGBClassifier(
    objective="multi:softprob",
    eval_metric="mlogloss",
    num_class=len(encoder.classes_),
    n_estimators=200,
    random_state=42
)

xgb.fit(X_train, y_train)

xgb_pred = xgb.predict(X_test)

print("XGBoost Accuracy:",
      accuracy_score(y_test, xgb_pred))

joblib.dump(xgb, "models/xgboost.pkl")

print("\nModels Saved Successfully!")