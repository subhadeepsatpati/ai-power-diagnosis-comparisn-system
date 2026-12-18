import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import joblib
import os


def preprocess_data(train_path):
    # Load dataset
    df = pd.read_csv(train_path)

    # Remove unwanted column if present
    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

    print("Original Dataset Shape:", df.shape)

    # Remove duplicate rows
    df = df.drop_duplicates()

    print("After Removing Duplicates:", df.shape)

    # Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum().sum())

    # Features and Target
    X = df.drop("prognosis", axis=1)
    y = df["prognosis"]

    # Encode labels
    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y)

    # Create models folder
    os.makedirs("models", exist_ok=True)

    # Save Label Encoder
    joblib.dump(label_encoder, "models/label_encoder.pkl")

    # Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y_encoded,
        test_size=0.20,
        random_state=42,
        stratify=y_encoded
    )

    print("\nTraining Shape:", X_train.shape)
    print("Testing Shape :", X_test.shape)

    return X_train, X_test, y_train, y_test


if __name__ == "__main__":
    preprocess_data("dataset/Training.csv")