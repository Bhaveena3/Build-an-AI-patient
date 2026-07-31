HEALTHCARE_SYSTEMS = [
    "AI treatment explanation tool",
    "Remote patient monitoring",
    "Video consultation",
    "Patient data sharing",
    "Online appointment booking",
    "NHS App",
    "Electronic health record",
    "Digital triage system",
    "Online symptom checker",
    "AI diagnostic assistant",
    "Personal health record",
    "Digital prescription service",
    "Virtual ward",
    "Health chatbot",
    "Clinical decision support"
]

# Categories for grouping
SYSTEM_CATEGORIES = {
    "AI treatment explanation tool": "Artificial Intelligence",
    "Remote patient monitoring": "Telehealth",
    "Video consultation": "Telehealth",
    "Patient data sharing": "Data Management",
    "Online appointment booking": "Administration",
    "NHS App": "Public Services",
    "Electronic health record": "Data Management",
    "Digital triage system": "Artificial Intelligence",
    "Online symptom checker": "Public Services",
    "AI diagnostic assistant": "Artificial Intelligence",
    "Personal health record": "Data Management",
    "Digital prescription service": "Administration",
    "Virtual ward": "Telehealth",
    "Health chatbot": "Artificial Intelligence",
    "Clinical decision support": "Clinical Tools"
}

# Predefined questions for each system
SYSTEM_QUESTIONS = {
    "AI treatment explanation tool": [
        "How do you feel about AI explaining your treatment options?",
        "Would you trust an AI to explain medical procedures?",
        "What concerns do you have about AI-based treatment explanations?"
    ],
    "Remote patient monitoring": [
        "How do you feel about being monitored at home?",
        "Would you use a device that tracks your health remotely?",
        "What are your concerns about remote monitoring?"
    ],
    "Video consultation": [
        "Have you used video consultations before?",
        "How comfortable are you with video consultations?",
        "What are the benefits and drawbacks of video consultations?"
    ],
    "NHS App": [
        "Have you used the NHS App?",
        "What features would you like to see in the NHS App?",
        "How could the NHS App be improved?"
    ],
    "Online symptom checker": [
        "Have you used online symptom checkers?",
        "How accurate do you think online symptom checkers are?",
        "Would you trust an online symptom checker over seeing a doctor?"
    ]
}

def get_system_questions(system_name):
    """Get predefined questions for a healthcare system"""
    return SYSTEM_QUESTIONS.get(system_name, [
        "What is your experience with this healthcare system?",
        "How could this system be improved?",
        "What are your main concerns about this system?"
    ])

def get_system_category(system_name):
    """Get the category of a healthcare system"""
    return SYSTEM_CATEGORIES.get(system_name, "Other")