IRRELEVANT_TOPICS = [
    "weather", "movie", "film", "music", "football", "sport",
    "joke", "politics", "holiday", "hobby", "favourite", "favorite",
    "food", "tv", "game", "celebrity", "song"
]


def is_irrelevant_question(question):
    q = question.lower()
    return any(topic in q for topic in IRRELEVANT_TOPICS)


def classify_question(question):
    q = question.lower()

    if is_irrelevant_question(q):
        return "irrelevant"

    if any(x in q for x in ["what brings", "why are you here", "problem", "complaint"]):
        return "main_complaint"

    if any(x in q for x in ["where", "location"]):
        return "location"

    if any(x in q for x in ["when", "start", "started", "began", "onset"]):
        return "onset"

    if any(x in q for x in ["scale", "score", "severe", "bad", "severity"]):
        return "severity"

    if any(x in q for x in ["type", "character", "feel like", "kind of pain"]):
        return "character"

    if any(x in q for x in ["sick", "nausea", "nauseous"]):
        return "nausea"

    if any(x in q for x in ["vomit", "vomiting", "threw up", "throw up"]):
        return "vomiting"

    if any(x in q for x in ["neck", "stiff"]):
        return "neck_stiffness"

    if any(x in q for x in ["light", "bright"]):
        return "photophobia"

    if any(x in q for x in ["confused", "confusion", "drowsy", "muddled"]):
        return "confusion"

    if any(x in q for x in ["collapse", "faint", "pass out", "blackout"]):
        return "collapse"

    if any(x in q for x in ["fever", "temperature", "hot", "shivery"]):
        return "fever"

    if any(x in q for x in ["appetite", "eating", "food"]):
        return "appetite"

    if any(x in q for x in ["move", "movement", "walking", "cough"]):
        return "movement"

    if any(x in q for x in ["spread", "radiate", "arm", "jaw"]):
        return "radiation"

    if any(x in q for x in ["breath", "breathless", "short of breath"]):
        return "breathlessness"

    if any(x in q for x in ["sweat", "sweating", "clammy"]):
        return "sweating"

    if any(x in q for x in ["activity", "exercise", "stairs", "walking"]):
        return "exertion"

    if any(x in q for x in ["rest", "better", "relief"]):
        return "relief"

    if any(x in q for x in ["phlegm", "sputum"]):
        return "sputum"

    if any(x in q for x in ["wheeze", "wheezing"]):
        return "wheeze"

    if any(x in q for x in ["smoke", "smoking"]):
        return "smoking"

    if any(x in q for x in ["medical history", "before", "previous", "condition"]):
        return "medical_history"

    if any(x in q for x in ["medication", "medicine", "tablets", "inhaler"]):
        return "medications"

    if any(x in q for x in ["allergy", "allergies"]):
        return "allergies"

    if any(x in q for x in ["chest"]):
        return "chest_pain"

    if any(x in q for x in ["cough"]):
        return "cough"

    if any(x in q for x in ["abdomen", "abdominal", "stomach", "tummy", "belly"]):
        return "abdominal_pain"

    if any(x in q for x in ["head", "headache"]):
        return "headache"

    return "unknown"


def get_allowed_patient_info(question_type, patient_state):
    if question_type == "irrelevant":
        return "The doctor asked something unrelated."

    if question_type in patient_state:
        return patient_state[question_type]

    if question_type in patient_state.get("associated_symptoms", {}):
        return patient_state["associated_symptoms"][question_type]

    if question_type in patient_state.get("negative_symptoms", {}):
        return patient_state["negative_symptoms"][question_type]

    return (
        patient_state.get("main_complaint", "") + ". " +
        patient_state.get("emotional_state", "")
    )