from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
import os
from datetime import datetime


def create_pdf(
    fullname,
    email,
    symptoms,
    rf_prediction,
    svm_prediction,
    xgb_prediction,
    doctor,
    precautions
):

    # ===========================================
    # Create reports folder
    # ===========================================

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    REPORT_DIR = os.path.join(BASE_DIR, "reports")

    os.makedirs(REPORT_DIR, exist_ok=True)

    filename = f"Diagnosis_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

    pdf_path = os.path.join(REPORT_DIR, filename)

    # ===========================================
    # PDF Document
    # ===========================================

    doc = SimpleDocTemplate(pdf_path)

    styles = getSampleStyleSheet()

    story = []

    # ===========================================
    # Title
    # ===========================================

    title_style = styles["Heading1"]

    title_style.alignment = TA_CENTER

    story.append(
        Paragraph(
            "AI-Powered Diagnosis Comparison System",
            title_style
        )
    )

    story.append(Spacer(1, 20))

    # ===========================================
    # Patient Details
    # ===========================================

    story.append(
        Paragraph(f"<b>Patient Name:</b> {fullname}", styles["Normal"])
    )

    story.append(
        Paragraph(f"<b>Email:</b> {email}", styles["Normal"])
    )

    story.append(
        Paragraph(
            f"<b>Date:</b> {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 15))

    # ===========================================
    # Symptoms
    # ===========================================

    story.append(
        Paragraph("<b>Selected Symptoms</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(", ".join(symptoms), styles["Normal"])
    )

    story.append(Spacer(1, 15))

    # ===========================================
    # Predictions
    # ===========================================

    story.append(
        Paragraph("<b>Prediction Results</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(f"Random Forest : {rf_prediction}", styles["Normal"])
    )

    story.append(
        Paragraph(f"SVM : {svm_prediction}", styles["Normal"])
    )

    story.append(
        Paragraph(f"XGBoost : {xgb_prediction}", styles["Normal"])
    )

    story.append(Spacer(1, 15))

    # ===========================================
    # Doctor
    # ===========================================

    story.append(
        Paragraph("<b>Recommended Doctor</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(doctor, styles["Normal"])
    )

    story.append(Spacer(1, 15))

    # ===========================================
    # Precautions
    # ===========================================

    story.append(
        Paragraph("<b>Precautions</b>", styles["Heading2"])
    )

    for item in precautions:
        story.append(
            Paragraph(f"• {item}", styles["Normal"])
        )

    story.append(Spacer(1, 20))

    # ===========================================
    # Footer
    # ===========================================

    story.append(
        Paragraph(
            "<b>This report is AI-generated and should not replace professional medical advice.</b>",
            styles["Normal"]
        )
    )

    doc.build(story)

    return pdf_path