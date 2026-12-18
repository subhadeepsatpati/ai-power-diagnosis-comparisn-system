# ===========================================
# Disease -> Precautions Mapping
# ===========================================

PRECAUTIONS = {

    "Fungal infection": [
        "Keep the affected area clean and dry",
        "Wear clean cotton clothes",
        "Avoid sharing towels",
        "Apply antifungal medicine"
    ],

    "Allergy": [
        "Avoid allergens",
        "Take prescribed antihistamines",
        "Drink plenty of water",
        "Consult a doctor if symptoms worsen"
    ],

    "GERD": [
        "Avoid spicy foods",
        "Eat small meals",
        "Do not lie down immediately after eating",
        "Reduce caffeine intake"
    ],

    "Diabetes": [
        "Monitor blood sugar regularly",
        "Exercise daily",
        "Avoid sugary foods",
        "Take medicines as prescribed"
    ],

    "Bronchial Asthma": [
        "Avoid dust and smoke",
        "Carry your inhaler",
        "Exercise moderately",
        "Follow your doctor's advice"
    ],

    "Hypertension": [
        "Reduce salt intake",
        "Exercise regularly",
        "Manage stress",
        "Check blood pressure frequently"
    ],

    "Migraine": [
        "Get enough sleep",
        "Avoid stress",
        "Stay hydrated",
        "Avoid bright lights if they trigger attacks"
    ],

    "Dengue": [
        "Drink plenty of fluids",
        "Take adequate rest",
        "Monitor temperature",
        "Consult a doctor immediately if symptoms worsen"
    ],

    "Malaria": [
        "Complete prescribed medication",
        "Drink plenty of water",
        "Use mosquito nets",
        "Take sufficient rest"
    ],

    "Typhoid": [
        "Drink boiled or filtered water",
        "Eat light, nutritious food",
        "Complete antibiotic course",
        "Maintain proper hygiene"
    ],

    "Heart attack": [
        "Seek emergency medical care immediately",
        "Take medicines exactly as prescribed",
        "Stop smoking",
        "Attend regular cardiac check-ups"
    ]
}

# ===========================================
# Function
# ===========================================

def get_precautions(disease_name):

    return PRECAUTIONS.get(
        disease_name,
        [
            "Consult a qualified doctor",
            "Take proper rest",
            "Drink sufficient water",
            "Follow prescribed medication"
        ]
    )