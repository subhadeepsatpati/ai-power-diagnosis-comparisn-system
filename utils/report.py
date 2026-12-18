import os
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

# ===========================================
# TEXT REPORT
# ===========================================

def generate_report(
    symptoms,
    rf_prediction,
    svm_prediction,
    xgb_prediction,
    doctor,
    precautions
):

    report = []

    report.append("=" * 60)
    report.append("AI-POWERED DIAGNOSIS COMPARISON SYSTEM")
    report.append("=" * 60)

    report.append("")
    report.append(
        "Generated On : " +
        datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    )

    report.append("")
    report.append("SELECTED SYMPTOMS")
    report.append("-" * 60)

    for symptom in symptoms:

        report.append(
            "• " +
            symptom.replace("_", " ").title()
        )

    report.append("")
    report.append("-" * 60)

    report.append(
        "Random Forest Prediction : " +
        rf_prediction
    )

    report.append(
        "Support Vector Machine : " +
        svm_prediction
    )

    report.append(
        "XGBoost Prediction : " +
        xgb_prediction
    )

    report.append("")
    report.append("-" * 60)

    report.append(
        "Recommended Specialist : " +
        doctor
    )

    report.append("")
    report.append("PRECAUTIONS")

    for item in precautions:

        report.append(
            "✔ " + item
        )

    report.append("")
    report.append("=" * 60)

    report.append(
        "This report is generated using "
        "Artificial Intelligence."
    )

    report.append(
        "Please consult a qualified doctor "
        "before taking any medication."
    )

    return "\n".join(report)


# ===========================================
# PDF REPORT
# ===========================================

def create_pdf(

    fullname,

    symptoms,

    rf_prediction,

    svm_prediction,

    xgb_prediction,

    rf_confidence,

    svm_confidence,

    xgb_confidence,

    doctor,

    precautions,

    description,

    causes,

    foods_to_eat,

    foods_to_avoid,

    treatment,

    prevention,

    risk_level,

    when_to_consult

):

    reports_folder = "reports"

    os.makedirs(
        reports_folder,
        exist_ok=True
    )

    filename = (
        fullname.replace(" ", "_")
        + "_Report.pdf"
    )

    pdf_path = os.path.join(
        reports_folder,
        filename
    )

    doc = SimpleDocTemplate(

        pdf_path,

        rightMargin=40,

        leftMargin=40,

        topMargin=40,

        bottomMargin=40

    )

    styles = getSampleStyleSheet()

    title_style = styles["Heading1"]
    title_style.alignment = TA_CENTER
    title_style.textColor = colors.darkblue

    heading_style = styles["Heading2"]
    heading_style.textColor = colors.darkblue

    normal_style = styles["BodyText"]

    story = []

    # ==========================================
    # REPORT TITLE
    # ==========================================

    story.append(
        Paragraph(
            "<b>AI-POWERED DIAGNOSIS COMPARISON SYSTEM</b>",
            title_style
        )
    )

    story.append(
        Paragraph(
            "<b>Brainware University</b>",
            styles["Heading3"]
        )
    )

    story.append(
        Paragraph(
            "Department of Computer Science & Engineering",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            "<b>AI Generated Medical Diagnosis Report</b>",
            styles["Heading2"]
        )
    )

    story.append(Spacer(1, 0.35 * inch))

    # ==========================================
    # PATIENT INFORMATION
    # ==========================================

    story.append(
        Paragraph(
            "<b>Patient Information</b>",
            heading_style
        )
    )

    patient_table = Table([

        ["Patient Name", fullname],

        ["Report ID",
         "AI-" + datetime.now().strftime("%Y%m%d%H%M%S")],

        ["Date",
         datetime.now().strftime("%d-%m-%Y")],

        ["Time",
         datetime.now().strftime("%I:%M %p")]

    ], colWidths=[170, 250])

    patient_table.setStyle(TableStyle([

        ("GRID", (0,0), (-1,-1), 1, colors.black),

        ("BACKGROUND", (0,0), (0,-1), colors.HexColor("#d6eaf8")),

        ("BACKGROUND", (1,0), (1,-1), colors.whitesmoke),

        ("FONTNAME", (0,0), (-1,-1), "Helvetica-Bold"),

        ("BOTTOMPADDING", (0,0), (-1,-1), 8),

        ("ALIGN", (0,0), (-1,-1), "LEFT")

    ]))

    story.append(patient_table)

    story.append(Spacer(1, 0.30 * inch))

    # ==========================================
    # SELECTED SYMPTOMS
    # ==========================================

    story.append(
        Paragraph(
            "<b>Selected Symptoms</b>",
            heading_style
        )
    )

    story.append(Spacer(1, 0.10 * inch))

    for symptom in symptoms:

        story.append(

            Paragraph(

                "&#10004; " +
                symptom.replace("_", " ").title(),

                normal_style

            )

        )

    story.append(Spacer(1, 0.30 * inch))

    # ==========================================
    # PREDICTION RESULTS
    # ==========================================

    story.append(
        Paragraph(
            "<b>Prediction Results</b>",
            heading_style
        )
    )

    prediction_table = Table([
    
        ["Machine Learning Model", "Predicted Disease", "Confidence"],
    
        [
            "Random Forest",
            rf_prediction,
            f"{rf_confidence}%"
        ],
    
        [
            "Support Vector Machine",
            svm_prediction,
            f"{svm_confidence}%"
        ],
    
        [
            "XGBoost",
            xgb_prediction,
            f"{xgb_confidence}%"
        ]
    
    ], colWidths=[180, 170, 90])

    prediction_table.setStyle(TableStyle([

        ("GRID", (0,0), (-1,-1), 1, colors.black),

        ("BACKGROUND", (0,0), (-1,0), colors.darkblue),

        ("TEXTCOLOR", (0,0), (-1,0), colors.white),

        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),

        ("ALIGN", (0,0), (-1,-1), "CENTER"),

        ("BACKGROUND", (0,1), (-1,-1), colors.beige),

        ("BOTTOMPADDING", (0,0), (-1,-1), 8)

    ]))

    story.append(prediction_table)

    story.append(Spacer(1, 0.30 * inch))
    
    # ==========================================
    # BEST MODEL
    # ==========================================
    
    best_model = max(
    
        [
    
            ("Random Forest", rf_confidence),
    
            ("Support Vector Machine", svm_confidence),
    
            ("XGBoost", xgb_confidence)
    
        ],
    
        key=lambda x: x[1]
    
    )
    
    story.append(
        Paragraph(
            "<b>Best Performing Model</b>",
            heading_style
        )
    )
    
    story.append(
        Paragraph(
            f"{best_model[0]} ({best_model[1]}%)",
            normal_style
        )
    )
    
    story.append(Spacer(1,0.30*inch))
    
    # ==========================================
    # FINAL PREDICTION
    # ==========================================

    story.append(
        Paragraph(
            "<b>Final Predicted Disease</b>",
            heading_style
        )
    )

    final_table = Table([

        [rf_prediction]

    ], colWidths=[420])

    final_table.setStyle(TableStyle([

        ("GRID", (0,0), (-1,-1), 1, colors.black),

        ("BACKGROUND", (0,0), (-1,-1), colors.lightyellow),

        ("TEXTCOLOR", (0,0), (-1,-1), colors.red),

        ("FONTNAME", (0,0), (-1,-1), "Helvetica-Bold"),

        ("FONTSIZE", (0,0), (-1,-1), 16),

        ("ALIGN", (0,0), (-1,-1), "CENTER"),

        ("BOTTOMPADDING", (0,0), (-1,-1), 12)

    ]))

    story.append(final_table)

    story.append(Spacer(1, 0.35 * inch))

    # ==========================================
    # DISEASE DESCRIPTION
    # ==========================================

    story.append(
        Paragraph(
            "<b>Disease Description</b>",
            heading_style
        )
    )

    story.append(
        Paragraph(
            description if description else "No description available.",
            normal_style
        )
    )

    story.append(Spacer(1, 0.25 * inch))


    # ==========================================
    # POSSIBLE CAUSES
    # ==========================================

    story.append(
        Paragraph(
            "<b>Possible Causes</b>",
            heading_style
        )
    )

    if causes:

        for cause in causes:

            story.append(
                Paragraph(
                    "&#8226; " + cause,
                    normal_style
                )
            )

    else:

        story.append(
            Paragraph(
                "No causes available.",
                normal_style
            )
        )

    story.append(Spacer(1, 0.25 * inch))


    # ==========================================
    # RECOMMENDED DOCTOR
    # ==========================================

    story.append(
        Paragraph(
            "<b>Recommended Specialist</b>",
            heading_style
        )
    )

    story.append(
        Paragraph(
            doctor,
            normal_style
        )
    )

    story.append(Spacer(1, 0.25 * inch))


    # ==========================================
    # TREATMENT
    # ==========================================

    story.append(
        Paragraph(
            "<b>Treatment</b>",
            heading_style
        )
    )

    if treatment:

        for item in treatment:

            story.append(
                Paragraph(
                    "&#10004; " + item,
                    normal_style
                )
            )

    else:

        story.append(
            Paragraph(
                "Consult a qualified doctor for proper treatment.",
                normal_style
            )
        )

    story.append(Spacer(1, 0.25 * inch))


    # ==========================================
    # PRECAUTIONS
    # ==========================================

    story.append(
        Paragraph(
            "<b>Recommended Precautions</b>",
            heading_style
        )
    )

    if precautions:

        for item in precautions:

            story.append(
                Paragraph(
                    "&#10004; " + item,
                    normal_style
                )
            )

    else:

        story.append(
            Paragraph(
                "No precautions available.",
                normal_style
            )
        )

    story.append(Spacer(1, 0.25 * inch))


    # ==========================================
    # PREVENTION
    # ==========================================

    story.append(
        Paragraph(
            "<b>Prevention</b>",
            heading_style
        )
    )

    if prevention:

        for item in prevention:

            story.append(
                Paragraph(
                    "&#10004; " + item,
                    normal_style
                )
            )

    else:

        story.append(
            Paragraph(
                "No prevention tips available.",
                normal_style
            )
        )

    story.append(Spacer(1, 0.25 * inch))


    # ==========================================
    # FOODS TO EAT
    # ==========================================

    story.append(
        Paragraph(
            "<b>Recommended Foods</b>",
            heading_style
        )
    )

    if foods_to_eat:

        for food in foods_to_eat:

            story.append(
                Paragraph(
                    "&#10004; " + food,
                    normal_style
                )
            )

    else:

        story.append(
            Paragraph(
                "No food recommendations available.",
                normal_style
            )
        )

    story.append(Spacer(1, 0.25 * inch))


    # ==========================================
    # FOODS TO AVOID
    # ==========================================

    story.append(
        Paragraph(
            "<b>Foods To Avoid</b>",
            heading_style
        )
    )

    if foods_to_avoid:

        for food in foods_to_avoid:

            story.append(
                Paragraph(
                    "&#10008; " + food,
                    normal_style
                )
            )

    else:

        story.append(
            Paragraph(
                "No food restrictions available.",
                normal_style
            )
        )

    story.append(Spacer(1, 0.25 * inch))


    # ==========================================
    # RISK LEVEL
    # ==========================================

    story.append(
        Paragraph(
            "<b>Risk Level</b>",
            heading_style
        )
    )

    risk_color = "green"

    if str(risk_level).lower() == "medium":
        risk_color = "orange"

    elif str(risk_level).lower() == "high":
        risk_color = "red"

    story.append(
        Paragraph(
            f"<font color='{risk_color}'><b>{risk_level}</b></font>",
            normal_style
        )
    )

    story.append(Spacer(1, 0.25 * inch))


    # ==========================================
    # WHEN TO CONSULT DOCTOR
    # ==========================================

    story.append(
        Paragraph(
            "<b>When to Consult a Doctor</b>",
            heading_style
        )
    )

    story.append(
        Paragraph(
            when_to_consult,
            normal_style
        )
    )

    story.append(Spacer(1, 0.35 * inch))

    # ==========================================
    # MEDICAL DISCLAIMER
    # ==========================================

    story.append(
        Paragraph(
            "<b>Medical Disclaimer</b>",
            heading_style
        )
    )

    disclaimer = """
    <b>Important:</b><br/><br/>

    This report has been generated by the
    <b>AI-Powered Diagnosis Comparison System</b>
    using Machine Learning algorithms.

    The prediction is based only on the symptoms selected
    by the user and should NOT be considered a confirmed
    medical diagnosis.

    This report is intended only for educational and
    research purposes.

    Always consult a qualified healthcare professional
    before taking any medicine or making medical decisions.

    In case of emergency or severe symptoms,
    immediately visit the nearest hospital.
    """

    story.append(
        Paragraph(
            disclaimer,
            normal_style
        )
    )

    story.append(Spacer(1, 0.40 * inch))


        # ==========================================
    # REPORT SUMMARY
    # ==========================================

    story.append(
        Paragraph(
            "<b>Report Summary</b>",
            heading_style
        )
    )

    summary_table = Table([

        ["Final Prediction", rf_prediction],

        ["Best Model", best_model[0]],

        ["Best Confidence", f"{best_model[1]}%"],

        ["Recommended Doctor", doctor],

        ["Risk Level", risk_level],

        ["Report Generated",
         datetime.now().strftime("%d-%m-%Y %H:%M")]

    ], colWidths=[180, 240])

    summary_table.setStyle(TableStyle([

        ("GRID", (0, 0), (-1, -1), 1, colors.black),

        ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),

        ("BACKGROUND", (1, 0), (1, -1), colors.whitesmoke),

        ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 8)

    ]))

    story.append(summary_table)

    story.append(Spacer(1, 0.40 * inch))

    # ==========================================
    # FOOTER
    # ==========================================

    footer = f"""
    <para align='center'>

    <font size='9' color='grey'>

    ------------------------------------------------------------<br/><br/>

    AI-POWERED DIAGNOSIS COMPARISON SYSTEM<br/>

    Department of Computer Science & Engineering<br/>

    Brainware University, Kolkata<br/><br/>

    Generated Automatically using Artificial Intelligence<br/>

    © {datetime.now().year} AI Diagnosis System. All Rights Reserved.

    </font>

    </para>
    """

    story.append(
        Paragraph(
            footer,
            styles["Normal"]
        )
    )


    # ==========================================
    # BUILD PDF
    # ==========================================

    doc.build(story)

    return pdf_path