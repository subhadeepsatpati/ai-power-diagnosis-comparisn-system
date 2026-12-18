# AI-Powered Diagnosis Comparison System

A Flask-based machine learning web application developed for **B.Tech CSE (AI & ML)** coursework at **Brainware University**. It compares **Random Forest**, **SVM (RBF)**, and **XGBoost** predictions on symptom inputs, maps results to specialist and precaution guidance, tracks prediction history in SQLite, and supports CSV and PDF report exports.

## Features
- **Authentication & Sessions:** User registration, login, and logout (`app.py`, SQLite).
- **Multi-Model Comparison:** Side-by-side predictions and confidence scores from Random Forest, RBF SVM, and XGBoost (`predictor.py`).
- **Clinical & Reference Info:** Disease profiles (`disease_data.py`), specialist mappings (`doctor.py`), and precaution lists (`precautions.py`).
- **History, Analytics & Exports:** Prediction logs (`history.html`), summary metrics (`dashboard.html`), CSV export (`/export_csv`), and PDF report generation (`/download_pdf`).
- **Evaluation Utilities:** Stratified train/test evaluation scripts (`evaluation.py`) and exploratory analysis (`dataset_analysis.ipynb`).

## Dataset & Artifacts
- **Training Data:** `dataset/Training.csv` (4,920 raw rows; 304 deduplicated rows, 132 binary symptom features, 41 prognosis classes).
- **Testing Data:** `dataset/Testing.csv` (42 rows).
- **Saved Models (`models/`):** `random_forest.pkl`, `svm.pkl`, `xgboost.pkl`, `label_encoder.pkl`.

## Setup & Run
```bash
pip install -r requirements.txt
python app.py