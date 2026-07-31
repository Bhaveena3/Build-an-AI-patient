# patient_state.py
PATIENT_PROFILES = {
    # ===== ANGINA PROFILES =====
    "angina_male_45_a": {
        "profile_label": "Male 45 - Angina",
        "name": "Robert",
        "age": 45,
        "age_group": "41-50",
        "gender": "Male",
        "condition": "angina",
        "hidden_diagnosis": "Angina",
        "main_complaint": "chest pain and tightness",
        "location": "center of my chest, sometimes radiating to my left arm",
        "onset": "it started about 30 minutes ago while I was walking",
        "severity": "7 out of 10",
        "character": "heavy pressure, like someone sitting on my chest",
        "associated_symptoms": {
            "shortness_of_breath": "I feel breathless",
            "sweating": "I'm sweating a lot",
            "nausea": "I feel a bit sick",
            "dizziness": "I feel lightheaded"
        },
        "negative_symptoms": {
            "headache": "No headache",
            "cough": "No cough",
            "fever": "No fever"
        },
        "medical_history": "High blood pressure, high cholesterol",
        "medications": "Lisinopril, Atorvastatin",
        "allergies": "No known allergies",
        "emotional_state": "worried and anxious about my heart",
        "speaking_style": "breathless, short answers"
    },
    "angina_female_55_b": {
        "profile_label": "Female 55 - Angina",
        "name": "Patricia",
        "age": 55,
        "age_group": "51-60",
        "gender": "Female",
        "condition": "angina",
        "hidden_diagnosis": "Angina",
        "main_complaint": "chest discomfort",
        "location": "center of chest, radiating to jaw and shoulders",
        "onset": "it started when I was doing housework",
        "severity": "6 out of 10",
        "character": "tightness and squeezing sensation",
        "associated_symptoms": {
            "shortness_of_breath": "I'm struggling to breathe properly",
            "sweating": "I'm clammy",
            "nausea": "I feel nauseous",
            "fatigue": "I feel exhausted"
        },
        "negative_symptoms": {
            "headache": "No headache",
            "cough": "No cough",
            "vomiting": "No vomiting"
        },
        "medical_history": "Diabetes, high blood pressure",
        "medications": "Metformin, Ramipril",
        "allergies": "Penicillin allergy",
        "emotional_state": "frightened and anxious",
        "speaking_style": "worried, breathless answers"
    },
    "angina_male_62_c": {
        "profile_label": "Male 62 - Angina",
        "name": "William",
        "age": 62,
        "age_group": "61-70",
        "gender": "Male",
        "condition": "angina",
        "hidden_diagnosis": "Angina",
        "main_complaint": "chest pain when walking",
        "location": "left side of my chest",
        "onset": "it comes on when I exert myself",
        "severity": "8 out of 10",
        "character": "crushing pain",
        "associated_symptoms": {
            "shortness_of_breath": "I get out of breath quickly",
            "sweating": "I break out in a sweat",
            "dizziness": "I feel dizzy",
            "nausea": "I feel sick"
        },
        "negative_symptoms": {
            "headache": "No headache",
            "cough": "No cough",
            "fever": "No fever"
        },
        "medical_history": "Heart attack 5 years ago, stents",
        "medications": "Aspirin, Clopidogrel, Bisoprolol",
        "allergies": "No known allergies",
        "emotional_state": "very worried, scared of another heart attack",
        "speaking_style": "short, strained answers"
    },
    "angina_female_48_d": {
        "profile_label": "Female 48 - Angina",
        "name": "Maria",
        "age": 48,
        "age_group": "41-50",
        "gender": "Female",
        "condition": "angina",
        "hidden_diagnosis": "Angina",
        "main_complaint": "chest tightness",
        "location": "center of chest, radiating to back",
        "onset": "it started during my morning walk",
        "severity": "7 out of 10",
        "character": "squeezing, pressure",
        "associated_symptoms": {
            "shortness_of_breath": "I can't catch my breath",
            "sweating": "I'm sweating",
            "nausea": "I feel sick to my stomach",
            "anxiety": "I feel really anxious"
        },
        "negative_symptoms": {
            "headache": "No headache",
            "cough": "No cough",
            "vomiting": "No vomiting"
        },
        "medical_history": "High cholesterol, family history of heart disease",
        "medications": "Atorvastatin",
        "allergies": "No known allergies",
        "emotional_state": "scared and anxious",
        "speaking_style": "worried, rapid answers"
    },
    "angina_male_68_e": {
        "profile_label": "Male 68 - Angina",
        "name": "James",
        "age": 68,
        "age_group": "61-70",
        "gender": "Male",
        "condition": "angina",
        "hidden_diagnosis": "Angina",
        "main_complaint": "chest pain and heaviness",
        "location": "center of chest",
        "onset": "it started when I was walking upstairs",
        "severity": "8 out of 10",
        "character": "heavy pressure",
        "associated_symptoms": {
            "shortness_of_breath": "I'm very breathless",
            "sweating": "I'm drenched in sweat",
            "dizziness": "I feel faint",
            "nausea": "I feel nauseous"
        },
        "negative_symptoms": {
            "headache": "No headache",
            "cough": "No cough",
            "fever": "No fever"
        },
        "medical_history": "High blood pressure, diabetes, previous stroke",
        "medications": "Ramipril, Metformin, Aspirin",
        "allergies": "No known allergies",
        "emotional_state": "terrified, thinks he's having a heart attack",
        "speaking_style": "breathless, panicked answers"
    },
    "angina_female_72_f": {
        "profile_label": "Female 72 - Angina",
        "name": "Dorothy",
        "age": 72,
        "age_group": "70+",
        "gender": "Female",
        "condition": "angina",
        "hidden_diagnosis": "Angina",
        "main_complaint": "chest discomfort",
        "location": "center of chest, radiating to left shoulder",
        "onset": "it started when I was gardening",
        "severity": "6 out of 10",
        "character": "pressure and tightness",
        "associated_symptoms": {
            "shortness_of_breath": "I'm struggling to breathe",
            "sweating": "I'm sweating",
            "nausea": "I feel sick",
            "fatigue": "I feel very tired"
        },
        "negative_symptoms": {
            "headache": "No headache",
            "cough": "No cough",
            "vomiting": "No vomiting"
        },
        "medical_history": "High blood pressure, osteoporosis",
        "medications": "Amlodipine, Calcium supplements",
        "allergies": "No known allergies",
        "emotional_state": "worried, tired",
        "speaking_style": "slow, tired answers"
    },
    "angina_male_50_g": {
        "profile_label": "Male 50 - Angina",
        "name": "David",
        "age": 50,
        "age_group": "41-50",
        "gender": "Male",
        "condition": "angina",
        "hidden_diagnosis": "Angina",
        "main_complaint": "chest pain and tightness",
        "location": "left side of chest",
        "onset": "it started during exercise",
        "severity": "7 out of 10",
        "character": "squeezing pain",
        "associated_symptoms": {
            "shortness_of_breath": "I'm out of breath",
            "sweating": "I'm sweating heavily",
            "dizziness": "I feel lightheaded",
            "nausea": "I feel sick"
        },
        "negative_symptoms": {
            "headache": "No headache",
            "cough": "No cough",
            "fever": "No fever"
        },
        "medical_history": "High cholesterol, smoker",
        "medications": "Atorvastatin",
        "allergies": "No known allergies",
        "emotional_state": "anxious, worried about his heart",
        "speaking_style": "worried, breathless answers"
    },
    "angina_female_60_h": {
        "profile_label": "Female 60 - Angina",
        "name": "Susan",
        "age": 60,
        "age_group": "51-60",
        "gender": "Female",
        "condition": "angina",
        "hidden_diagnosis": "Angina",
        "main_complaint": "chest tightness",
        "location": "center of chest",
        "onset": "it started when I was walking",
        "severity": "6 out of 10",
        "character": "pressure sensation",
        "associated_symptoms": {
            "shortness_of_breath": "I'm breathless",
            "sweating": "I'm sweating",
            "nausea": "I feel nauseous",
            "anxiety": "I feel really anxious"
        },
        "negative_symptoms": {
            "headache": "No headache",
            "cough": "No cough",
            "vomiting": "No vomiting"
        },
        "medical_history": "High blood pressure, diabetes",
        "medications": "Ramipril, Metformin, Aspirin",
        "allergies": "Sulfa allergy",
        "emotional_state": "scared and anxious",
        "speaking_style": "short, worried answers"
    },
    "angina_male_55_i": {
        "profile_label": "Male 55 - Angina",
        "name": "Michael",
        "age": 55,
        "age_group": "51-60",
        "gender": "Male",
        "condition": "angina",
        "hidden_diagnosis": "Angina",
        "main_complaint": "chest pain",
        "location": "center of chest, radiating to both arms",
        "onset": "it started during stress at work",
        "severity": "7 out of 10",
        "character": "crushing, heavy pain",
        "associated_symptoms": {
            "shortness_of_breath": "I'm struggling to breathe",
            "sweating": "I'm sweating",
            "dizziness": "I feel dizzy",
            "nausea": "I feel sick"
        },
        "negative_symptoms": {
            "headache": "No headache",
            "cough": "No cough",
            "fever": "No fever"
        },
        "medical_history": "High blood pressure, high cholesterol, smoker",
        "medications": "Lisinopril, Atorvastatin",
        "allergies": "No known allergies",
        "emotional_state": "very scared, thinks he's having a heart attack",
        "speaking_style": "panicked, breathless answers"
    },
    "angina_female_65_j": {
        "profile_label": "Female 65 - Angina",
        "name": "Margaret",
        "age": 65,
        "age_group": "61-70",
        "gender": "Female",
        "condition": "angina",
        "hidden_diagnosis": "Angina",
        "main_complaint": "chest discomfort",
        "location": "chest and jaw",
        "onset": "it started when I was shopping",
        "severity": "5 out of 10",
        "character": "tightness",
        "associated_symptoms": {
            "shortness_of_breath": "I'm breathless",
            "sweating": "I feel clammy",
            "nausea": "I feel sick",
            "fatigue": "I'm tired"
        },
        "negative_symptoms": {
            "headache": "No headache",
            "cough": "No cough",
            "vomiting": "No vomiting"
        },
        "medical_history": "High blood pressure, arthritis",
        "medications": "Amlodipine, Ibuprofen as needed",
        "allergies": "No known allergies",
        "emotional_state": "worried and uncomfortable",
        "speaking_style": "slow, tired answers"
    },

    # ===== COPD PROFILES =====
    "copd_male_58_a": {
        "profile_label": "Male 58 - COPD",
        "name": "John",
        "age": 58,
        "age_group": "51-60",
        "gender": "Male",
        "condition": "copd",
        "hidden_diagnosis": "COPD",
        "main_complaint": "persistent cough and breathlessness",
        "location": "my chest feels tight",
        "onset": "it's been getting worse over the last few years",
        "severity": "7 out of 10",
        "character": "constant cough, wheeze, and feeling breathless",
        "associated_symptoms": {
            "cough": "I have a chronic cough",
            "wheeze": "I wheeze a lot, especially in the mornings",
            "phlegm": "I produce a lot of phlegm",
            "shortness_of_breath": "I get short of breath very easily",
            "fatigue": "I feel tired all the time"
        },
        "negative_symptoms": {
            "fever": "No fever",
            "chest_pain": "No chest pain",
            "headache": "No headache"
        },
        "medical_history": "Smoker for 40 years",
        "medications": "Salbutamol inhaler, Spiriva",
        "allergies": "No known allergies",
        "emotional_state": "frustrated and tired of being breathless",
        "speaking_style": "breathless, short sentences"
    },
    "copd_female_62_b": {
        "profile_label": "Female 62 - COPD",
        "name": "Anne",
        "age": 62,
        "age_group": "61-70",
        "gender": "Female",
        "condition": "copd",
        "hidden_diagnosis": "COPD",
        "main_complaint": "cough and difficulty breathing",
        "location": "tightness in my chest",
        "onset": "it's been gradually worsening over the years",
        "severity": "6 out of 10",
        "character": "persistent cough, wheeze",
        "associated_symptoms": {
            "cough": "I cough all the time",
            "wheeze": "I wheeze at night",
            "phlegm": "I have a lot of phlegm",
            "shortness_of_breath": "I struggle to breathe after any activity",
            "fatigue": "I'm exhausted"
        },
        "negative_symptoms": {
            "fever": "No fever",
            "chest_pain": "No chest pain",
            "headache": "No headache"
        },
        "medical_history": "Ex-smoker, quit 5 years ago",
        "medications": "Symbicort, Ventolin",
        "allergies": "No known allergies",
        "emotional_state": "worried about getting worse",
        "speaking_style": "tired, breathless answers"
    },
    "copd_male_65_c": {
        "profile_label": "Male 65 - COPD",
        "name": "George",
        "age": 65,
        "age_group": "61-70",
        "gender": "Male",
        "condition": "copd",
        "hidden_diagnosis": "COPD",
        "main_complaint": "worsening cough and wheezing",
        "location": "chest tightness",
        "onset": "it's been getting worse over the last year",
        "severity": "8 out of 10",
        "character": "constant cough, severe wheeze",
        "associated_symptoms": {
            "cough": "I can't stop coughing",
            "wheeze": "I wheeze constantly",
            "phlegm": "I produce a lot of phlegm, sometimes yellow",
            "shortness_of_breath": "I get breathless from walking",
            "fatigue": "I'm exhausted"
        },
        "negative_symptoms": {
            "fever": "No fever",
            "chest_pain": "No chest pain",
            "headache": "No headache"
        },
        "medical_history": "Smoker for 45 years, has had chest infections",
        "medications": "Seretide, Salbutamol, oxygen at home",
        "allergies": "No known allergies",
        "emotional_state": "depressed, struggling to cope",
        "speaking_style": "breathless, slow answers"
    },
    "copd_female_70_d": {
        "profile_label": "Female 70 - COPD",
        "name": "Mary",
        "age": 70,
        "age_group": "70+",
        "gender": "Female",
        "condition": "copd",
        "hidden_diagnosis": "COPD",
        "main_complaint": "cough and breathlessness",
        "location": "chest tightness",
        "onset": "it's been progressing over the last 10 years",
        "severity": "7 out of 10",
        "character": "persistent cough, wheeze, breathlessness",
        "associated_symptoms": {
            "cough": "I cough a lot",
            "wheeze": "I wheeze",
            "phlegm": "I have a lot of phlegm",
            "shortness_of_breath": "I can't catch my breath",
            "fatigue": "I'm always tired"
        },
        "negative_symptoms": {
            "fever": "No fever",
            "chest_pain": "No chest pain",
            "headache": "No headache"
        },
        "medical_history": "Ex-smoker, chronic bronchitis",
        "medications": "Fostair, Ventolin",
        "allergies": "Penicillin allergy",
        "emotional_state": "worried and tired",
        "speaking_style": "slow, breathless answers"
    },
    "copd_male_50_e": {
        "profile_label": "Male 50 - COPD",
        "name": "Peter",
        "age": 50,
        "age_group": "41-50",
        "gender": "Male",
        "condition": "copd",
        "hidden_diagnosis": "COPD",
        "main_complaint": "chronic cough and wheezing",
        "location": "chest tightness",
        "onset": "started about 5 years ago",
        "severity": "5 out of 10",
        "character": "persistent cough, wheeze",
        "associated_symptoms": {
            "cough": "I cough every day",
            "wheeze": "I wheeze when I exercise",
            "phlegm": "I have phlegm every morning",
            "shortness_of_breath": "I get out of breath quickly",
            "fatigue": "I'm tired"
        },
        "negative_symptoms": {
            "fever": "No fever",
            "chest_pain": "No chest pain",
            "headache": "No headache"
        },
        "medical_history": "Smoker, has had bronchitis",
        "medications": "Salbutamol",
        "allergies": "No known allergies",
        "emotional_state": "concerned about his health",
        "speaking_style": "short, breathless answers"
    },
    "copd_female_55_f": {
        "profile_label": "Female 55 - COPD",
        "name": "Catherine",
        "age": 55,
        "age_group": "51-60",
        "gender": "Female",
        "condition": "copd",
        "hidden_diagnosis": "COPD",
        "main_complaint": "persistent cough and breathlessness",
        "location": "chest tightness",
        "onset": "it's been worsening for 3 years",
        "severity": "6 out of 10",
        "character": "constant cough, wheeze",
        "associated_symptoms": {
            "cough": "I cough all the time",
            "wheeze": "I wheeze at night",
            "phlegm": "I produce a lot of phlegm",
            "shortness_of_breath": "I get breathless easily",
            "fatigue": "I'm tired"
        },
        "negative_symptoms": {
            "fever": "No fever",
            "chest_pain": "No chest pain",
            "headache": "No headache"
        },
        "medical_history": "Ex-smoker, asthma as a child",
        "medications": "Symbicort, Salbutamol",
        "allergies": "No known allergies",
        "emotional_state": "frustrated and worried",
        "speaking_style": "short, breathless answers"
    },
    "copd_male_72_g": {
        "profile_label": "Male 72 - COPD",
        "name": "Thomas",
        "age": 72,
        "age_group": "70+",
        "gender": "Male",
        "condition": "copd",
        "hidden_diagnosis": "COPD",
        "main_complaint": "severe cough and breathlessness",
        "location": "chest tightness",
        "onset": "it's been getting worse over the years",
        "severity": "8 out of 10",
        "character": "chronic cough, severe wheeze",
        "associated_symptoms": {
            "cough": "I can't stop coughing",
            "wheeze": "I wheeze constantly",
            "phlegm": "I produce a lot of phlegm",
            "shortness_of_breath": "I get breathless from small activities",
            "fatigue": "I'm exhausted"
        },
        "negative_symptoms": {
            "fever": "No fever",
            "chest_pain": "No chest pain",
            "headache": "No headache"
        },
        "medical_history": "Smoker for 55 years, frequent chest infections",
        "medications": "Spiriva, Ventolin, Prednisolone PRN",
        "allergies": "No known allergies",
        "emotional_state": "depressed, feels hopeless",
        "speaking_style": "slow, breathless, strained"
    },
    "copd_female_48_h": {
        "profile_label": "Female 48 - COPD",
        "name": "Jennifer",
        "age": 48,
        "age_group": "41-50",
        "gender": "Female",
        "condition": "copd",
        "hidden_diagnosis": "COPD",
        "main_complaint": "persistent cough and wheezing",
        "location": "chest tightness",
        "onset": "started gradually over the last 2 years",
        "severity": "5 out of 10",
        "character": "cough, wheeze, breathlessness",
        "associated_symptoms": {
            "cough": "I have a chronic cough",
            "wheeze": "I wheeze",
            "phlegm": "I have phlegm",
            "shortness_of_breath": "I get out of breath",
            "fatigue": "I'm tired"
        },
        "negative_symptoms": {
            "fever": "No fever",
            "chest_pain": "No chest pain",
            "headache": "No headache"
        },
        "medical_history": "Smoker, history of chest infections",
        "medications": "Ventolin",
        "allergies": "No known allergies",
        "emotional_state": "worried, anxious",
        "speaking_style": "short, breathless answers"
    },
    "copd_male_60_i": {
        "profile_label": "Male 60 - COPD",
        "name": "Charles",
        "age": 60,
        "age_group": "51-60",
        "gender": "Male",
        "condition": "copd",
        "hidden_diagnosis": "COPD",
        "main_complaint": "cough and breathing difficulty",
        "location": "chest tightness",
        "onset": "it's been progressively worsening",
        "severity": "6 out of 10",
        "character": "chronic cough, wheeze",
        "associated_symptoms": {
            "cough": "I cough frequently",
            "wheeze": "I wheeze",
            "phlegm": "I have a lot of phlegm",
            "shortness_of_breath": "I get breathless easily",
            "fatigue": "I'm tired"
        },
        "negative_symptoms": {
            "fever": "No fever",
            "chest_pain": "No chest pain",
            "headache": "No headache"
        },
        "medical_history": "Smoker for 40 years, has had pneumonia",
        "medications": "Seretide, Salbutamol",
        "allergies": "No known allergies",
        "emotional_state": "frustrated and tired",
        "speaking_style": "breathless, slow answers"
    },
    "copd_female_67_j": {
        "profile_label": "Female 67 - COPD",
        "name": "Elizabeth",
        "age": 67,
        "age_group": "61-70",
        "gender": "Female",
        "condition": "copd",
        "hidden_diagnosis": "COPD",
        "main_complaint": "severe cough and breathlessness",
        "location": "chest tightness",
        "onset": "it's been worsening for 5 years",
        "severity": "7 out of 10",
        "character": "chronic cough, wheeze, breathlessness",
        "associated_symptoms": {
            "cough": "I can't stop coughing",
            "wheeze": "I wheeze all the time",
            "phlegm": "I produce a lot of phlegm",
            "shortness_of_breath": "I struggle to breathe",
            "fatigue": "I'm exhausted"
        },
        "negative_symptoms": {
            "fever": "No fever",
            "chest_pain": "No chest pain",
            "headache": "No headache"
        },
        "medical_history": "Ex-smoker, chronic bronchitis",
        "medications": "Symbicort, Ventolin, oxygen PRN",
        "allergies": "No known allergies",
        "emotional_state": "depressed, anxious about her health",
        "speaking_style": "slow, breathless, strained answers"
    },

    # ===== SUBARACHNOID HAEMORRHAGE PROFILES =====
    # (keeping existing SAH profiles and adding more)
    "sah_female_18_30_a": {
        "profile_label": "Female 18-30 - SAH",
        "name": "Sarah",
        "age": 26,
        "age_group": "18-30",
        "gender": "Female",
        "condition": "sah",
        "hidden_diagnosis": "Subarachnoid Haemorrhage",
        "main_complaint": "sudden severe headache",
        "location": "all over my head, but worst at the back",
        "onset": "it started suddenly about one hour ago",
        "severity": "10 out of 10, the worst headache I have ever had",
        "character": "sharp, explosive, and unbearable",
        "associated_symptoms": {
            "nausea": "I feel very sick.",
            "vomiting": "I vomited once after the headache started.",
            "neck_stiffness": "My neck feels stiff and painful.",
            "photophobia": "Bright light makes it worse.",
            "confusion": "I feel confused and frightened.",
            "collapse": "I briefly felt like I might pass out."
        },
        "negative_symptoms": {
            "chest_pain": "No, I do not have chest pain.",
            "cough": "No, I do not have a cough.",
            "abdominal_pain": "No, my stomach is not the problem."
        },
        "medical_history": "I am usually healthy and do not get headaches like this.",
        "medications": "I am not taking regular medication.",
        "allergies": "I do not know of any allergies.",
        "emotional_state": "scared, distressed, and in pain",
        "speaking_style": "short, anxious answers"
    },
    "sah_male_18_30_b": {
        "profile_label": "Male 18-30 - SAH",
        "name": "Adam",
        "age": 28,
        "age_group": "18-30",
        "gender": "Male",
        "condition": "sah",
        "hidden_diagnosis": "Subarachnoid Haemorrhage",
        "main_complaint": "sudden severe headache",
        "location": "mainly at the back of my head",
        "onset": "it came on very suddenly while I was at home",
        "severity": "10 out of 10, I have never felt anything like this",
        "character": "like something burst or exploded in my head",
        "associated_symptoms": {
            "nausea": "I feel really sick.",
            "vomiting": "I threw up after the headache started.",
            "neck_stiffness": "My neck feels very stiff.",
            "photophobia": "The light is hurting my eyes.",
            "confusion": "I feel a bit confused and not fully with it.",
            "collapse": "I nearly collapsed when it started."
        },
        "negative_symptoms": {
            "chest_pain": "No, I do not have chest pain.",
            "cough": "No, I have not been coughing.",
            "abdominal_pain": "No, my stomach is not hurting."
        },
        "medical_history": "I am usually fit and healthy.",
        "medications": "I do not take regular medication.",
        "allergies": "I have no known allergies.",
        "emotional_state": "frightened, confused, and in severe pain",
        "speaking_style": "brief, strained answers"
    },
    "sah_female_35_c": {
        "profile_label": "Female 35 - SAH",
        "name": "Emma",
        "age": 35,
        "age_group": "31-40",
        "gender": "Female",
        "condition": "sah",
        "hidden_diagnosis": "Subarachnoid Haemorrhage",
        "main_complaint": "sudden, severe headache",
        "location": "back of my head",
        "onset": "it started suddenly during exercise",
        "severity": "10 out of 10",
        "character": "thunderclap headache",
        "associated_symptoms": {
            "nausea": "I feel very sick",
            "vomiting": "I've been sick",
            "neck_stiffness": "My neck is stiff",
            "photophobia": "The light is too bright",
            "confusion": "I feel confused",
            "collapse": "I almost collapsed"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "abdominal_pain": "No abdominal pain"
        },
        "medical_history": "Migraines, but not like this",
        "medications": "Paracetamol only",
        "allergies": "No known allergies",
        "emotional_state": "terrified, in severe pain",
        "speaking_style": "short, frightened answers"
    },
    "sah_male_42_d": {
        "profile_label": "Male 42 - SAH",
        "name": "Daniel",
        "age": 42,
        "age_group": "41-50",
        "gender": "Male",
        "condition": "sah",
        "hidden_diagnosis": "Subarachnoid Haemorrhage",
        "main_complaint": "sudden worst headache ever",
        "location": "all over my head",
        "onset": "it started suddenly while I was working",
        "severity": "10 out of 10",
        "character": "explosive, bursting pain",
        "associated_symptoms": {
            "nausea": "I feel sick",
            "vomiting": "I vomited",
            "neck_stiffness": "My neck is stiff",
            "photophobia": "I can't stand the light",
            "confusion": "I'm confused",
            "collapse": "I fainted briefly"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "abdominal_pain": "No abdominal pain"
        },
        "medical_history": "High blood pressure",
        "medications": "Ramipril",
        "allergies": "No known allergies",
        "emotional_state": "scared and confused",
        "speaking_style": "confused, slow answers"
    },
    "sah_female_50_e": {
        "profile_label": "Female 50 - SAH",
        "name": "Lisa",
        "age": 50,
        "age_group": "41-50",
        "gender": "Female",
        "condition": "sah",
        "hidden_diagnosis": "Subarachnoid Haemorrhage",
        "main_complaint": "sudden severe headache",
        "location": "back of my head and neck",
        "onset": "it started suddenly during my walk",
        "severity": "10 out of 10",
        "character": "sudden, severe, thunderclap",
        "associated_symptoms": {
            "nausea": "I feel sick",
            "vomiting": "I've been sick",
            "neck_stiffness": "My neck is stiff",
            "photophobia": "The light hurts my eyes",
            "confusion": "I'm confused",
            "collapse": "I felt faint"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "abdominal_pain": "No abdominal pain"
        },
        "medical_history": "Migraines, high blood pressure",
        "medications": "Amlodipine, Paracetamol",
        "allergies": "No known allergies",
        "emotional_state": "very scared, in severe pain",
        "speaking_style": "worried, slow answers"
    },
    "sah_male_55_f": {
        "profile_label": "Male 55 - SAH",
        "name": "James",
        "age": 55,
        "age_group": "51-60",
        "gender": "Male",
        "condition": "sah",
        "hidden_diagnosis": "Subarachnoid Haemorrhage",
        "main_complaint": "sudden worst headache",
        "location": "across my head, neck",
        "onset": "it started suddenly at home",
        "severity": "10 out of 10",
        "character": "like being hit in the head",
        "associated_symptoms": {
            "nausea": "I feel sick",
            "vomiting": "I vomited",
            "neck_stiffness": "My neck is stiff and painful",
            "photophobia": "Light is unbearable",
            "confusion": "I'm confused",
            "collapse": "I nearly blacked out"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "abdominal_pain": "No abdominal pain"
        },
        "medical_history": "High blood pressure, diabetes",
        "medications": "Lisinopril, Metformin",
        "allergies": "No known allergies",
        "emotional_state": "terrified, in severe pain",
        "speaking_style": "short, panicked answers"
    },
    "sah_female_60_g": {
        "profile_label": "Female 60 - SAH",
        "name": "Linda",
        "age": 60,
        "age_group": "51-60",
        "gender": "Female",
        "condition": "sah",
        "hidden_diagnosis": "Subarachnoid Haemorrhage",
        "main_complaint": "sudden severe headache",
        "location": "all over, worst at the back",
        "onset": "it started suddenly this morning",
        "severity": "10 out of 10",
        "character": "sharp, sudden, thunderclap",
        "associated_symptoms": {
            "nausea": "I feel sick",
            "vomiting": "I've been sick",
            "neck_stiffness": "My neck is stiff",
            "photophobia": "I can't handle the light",
            "confusion": "I'm confused",
            "collapse": "I felt faint"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "abdominal_pain": "No abdominal pain"
        },
        "medical_history": "High blood pressure, migraines",
        "medications": "Ramipril, Paracetamol",
        "allergies": "Penicillin allergy",
        "emotional_state": "frightened, in severe pain",
        "speaking_style": "worried, slow answers"
    },
    "sah_male_65_h": {
        "profile_label": "Male 65 - SAH",
        "name": "Robert",
        "age": 65,
        "age_group": "61-70",
        "gender": "Male",
        "condition": "sah",
        "hidden_diagnosis": "Subarachnoid Haemorrhage",
        "main_complaint": "sudden worst headache",
        "location": "back of head and neck",
        "onset": "it started suddenly during gardening",
        "severity": "10 out of 10",
        "character": "sudden, severe, explosive",
        "associated_symptoms": {
            "nausea": "I feel sick",
            "vomiting": "I vomited",
            "neck_stiffness": "My neck is stiff",
            "photophobia": "I can't stand light",
            "confusion": "I'm confused",
            "collapse": "I nearly collapsed"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "abdominal_pain": "No abdominal pain"
        },
        "medical_history": "High blood pressure, heart disease",
        "medications": "Aspirin, Bisoprolol, Ramipril",
        "allergies": "No known allergies",
        "emotional_state": "terrified, in severe pain",
        "speaking_style": "short, panicked answers"
    },
    "sah_female_72_i": {
        "profile_label": "Female 72 - SAH",
        "name": "Margaret",
        "age": 72,
        "age_group": "70+",
        "gender": "Female",
        "condition": "sah",
        "hidden_diagnosis": "Subarachnoid Haemorrhage",
        "main_complaint": "sudden severe headache",
        "location": "all over my head",
        "onset": "it started suddenly this afternoon",
        "severity": "10 out of 10",
        "character": "sudden, crushing pain",
        "associated_symptoms": {
            "nausea": "I feel sick",
            "vomiting": "I've been sick",
            "neck_stiffness": "My neck is stiff",
            "photophobia": "I can't tolerate light",
            "confusion": "I feel confused",
            "collapse": "I almost passed out"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "abdominal_pain": "No abdominal pain"
        },
        "medical_history": "High blood pressure, atrial fibrillation",
        "medications": "Warfarin, Amlodipine",
        "allergies": "No known allergies",
        "emotional_state": "very scared, confused",
        "speaking_style": "slow, confused answers"
    },
    "sah_male_45_j": {
        "profile_label": "Male 45 - SAH",
        "name": "Richard",
        "age": 45,
        "age_group": "41-50",
        "gender": "Male",
        "condition": "sah",
        "hidden_diagnosis": "Subarachnoid Haemorrhage",
        "main_complaint": "sudden severe headache",
        "location": "back of my head",
        "onset": "it started suddenly during stress",
        "severity": "10 out of 10",
        "character": "thunderclap headache",
        "associated_symptoms": {
            "nausea": "I feel sick",
            "vomiting": "I vomited",
            "neck_stiffness": "My neck is stiff",
            "photophobia": "Light makes it worse",
            "confusion": "I'm confused",
            "collapse": "I fainted"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "abdominal_pain": "No abdominal pain"
        },
        "medical_history": "Family history of aneurysms",
        "medications": "No regular medication",
        "allergies": "No known allergies",
        "emotional_state": "terrified, in severe pain",
        "speaking_style": "panicked, breathless answers"
    },

    # ===== APPENDICITIS PROFILES =====
    "appendicitis_male_20_a": {
        "profile_label": "Male 20 - Appendicitis",
        "name": "Alex",
        "age": 20,
        "age_group": "18-30",
        "gender": "Male",
        "condition": "appendicitis",
        "hidden_diagnosis": "Appendicitis",
        "main_complaint": "severe stomach pain",
        "location": "right lower side of my abdomen",
        "onset": "it started yesterday, getting worse",
        "severity": "8 out of 10",
        "character": "sharp, stabbing pain",
        "associated_symptoms": {
            "nausea": "I feel sick",
            "vomiting": "I've vomited twice",
            "fever": "I feel hot and feverish",
            "loss_of_appetite": "I don't want to eat anything",
            "referred_pain": "The pain started near my belly button"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "headache": "No headache"
        },
        "medical_history": "Healthy, no significant history",
        "medications": "None",
        "allergies": "No known allergies",
        "emotional_state": "worried, in pain",
        "speaking_style": "short, painful answers"
    },
    "appendicitis_female_25_b": {
        "profile_label": "Female 25 - Appendicitis",
        "name": "Sophie",
        "age": 25,
        "age_group": "18-30",
        "gender": "Female",
        "condition": "appendicitis",
        "hidden_diagnosis": "Appendicitis",
        "main_complaint": "abdominal pain",
        "location": "right lower abdomen, moving",
        "onset": "started 2 days ago, getting worse",
        "severity": "7 out of 10",
        "character": "cramping then sharp pain",
        "associated_symptoms": {
            "nausea": "I feel nauseous",
            "vomiting": "I've been sick once",
            "fever": "I have a temperature",
            "loss_of_appetite": "I don't feel like eating",
            "referred_pain": "Started around my navel"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "headache": "No headache"
        },
        "medical_history": "Healthy",
        "medications": "Birth control pill",
        "allergies": "No known allergies",
        "emotional_state": "worried and in pain",
        "speaking_style": "brief, uncomfortable answers"
    },
    "appendicitis_male_32_c": {
        "profile_label": "Male 32 - Appendicitis",
        "name": "Mark",
        "age": 32,
        "age_group": "31-40",
        "gender": "Male",
        "condition": "appendicitis",
        "hidden_diagnosis": "Appendicitis",
        "main_complaint": "severe abdominal pain",
        "location": "right lower abdomen",
        "onset": "started yesterday, progressively worsening",
        "severity": "9 out of 10",
        "character": "sharp, constant pain",
        "associated_symptoms": {
            "nausea": "I feel very sick",
            "vomiting": "I've been sick several times",
            "fever": "I have a high temperature",
            "loss_of_appetite": "I can't eat",
            "referred_pain": "Started in the middle of my stomach"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "headache": "No headache"
        },
        "medical_history": "Healthy",
        "medications": "None",
        "allergies": "No known allergies",
        "emotional_state": "very worried, in severe pain",
        "speaking_style": "short, strained answers"
    },
    "appendicitis_female_38_d": {
        "profile_label": "Female 38 - Appendicitis",
        "name": "Rachel",
        "age": 38,
        "age_group": "31-40",
        "gender": "Female",
        "condition": "appendicitis",
        "hidden_diagnosis": "Appendicitis",
        "main_complaint": "abdominal pain and sickness",
        "location": "right lower side",
        "onset": "started yesterday evening",
        "severity": "7 out of 10",
        "character": "dull then sharp pain",
        "associated_symptoms": {
            "nausea": "I feel nauseous",
            "vomiting": "I've been sick twice",
            "fever": "I feel feverish",
            "loss_of_appetite": "I don't want to eat",
            "referred_pain": "Pain moved to the right side"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "headache": "No headache"
        },
        "medical_history": "Healthy, previous pregnancy",
        "medications": "None",
        "allergies": "Penicillin allergy",
        "emotional_state": "worried, uncomfortable",
        "speaking_style": "short, pained answers"
    },
    "appendicitis_male_45_e": {
        "profile_label": "Male 45 - Appendicitis",
        "name": "Steve",
        "age": 45,
        "age_group": "41-50",
        "gender": "Male",
        "condition": "appendicitis",
        "hidden_diagnosis": "Appendicitis",
        "main_complaint": "abdominal pain",
        "location": "right lower abdomen",
        "onset": "started 2 days ago, getting worse",
        "severity": "8 out of 10",
        "character": "constant sharp pain",
        "associated_symptoms": {
            "nausea": "I feel sick",
            "vomiting": "I vomited this morning",
            "fever": "I have a temperature",
            "loss_of_appetite": "I can't eat",
            "referred_pain": "Started around my belly button"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "headache": "No headache"
        },
        "medical_history": "Healthy, occasional heartburn",
        "medications": "Omeprazole as needed",
        "allergies": "No known allergies",
        "emotional_state": "worried and in pain",
        "speaking_style": "strained, brief answers"
    },
    "appendicitis_female_52_f": {
        "profile_label": "Female 52 - Appendicitis",
        "name": "Diane",
        "age": 52,
        "age_group": "51-60",
        "gender": "Female",
        "condition": "appendicitis",
        "hidden_diagnosis": "Appendicitis",
        "main_complaint": "pain in my stomach",
        "location": "right lower side",
        "onset": "started today, rapidly worsening",
        "severity": "7 out of 10",
        "character": "sharp, stabbing pain",
        "associated_symptoms": {
            "nausea": "I feel nauseous",
            "vomiting": "I've been sick",
            "fever": "I feel feverish",
            "loss_of_appetite": "I don't feel like eating",
            "referred_pain": "Pain started near my belly button"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "headache": "No headache"
        },
        "medical_history": "High blood pressure",
        "medications": "Amlodipine",
        "allergies": "No known allergies",
        "emotional_state": "worried, in pain",
        "speaking_style": "short, pained answers"
    },
    "appendicitis_male_58_g": {
        "profile_label": "Male 58 - Appendicitis",
        "name": "Paul",
        "age": 58,
        "age_group": "51-60",
        "gender": "Male",
        "condition": "appendicitis",
        "hidden_diagnosis": "Appendicitis",
        "main_complaint": "severe abdominal pain",
        "location": "right lower abdomen",
        "onset": "started yesterday, getting much worse",
        "severity": "8 out of 10",
        "character": "constant sharp pain",
        "associated_symptoms": {
            "nausea": "I feel very sick",
            "vomiting": "I've been sick",
            "fever": "I have a temperature",
            "loss_of_appetite": "I can't eat anything",
            "referred_pain": "Pain started in the middle of my abdomen"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "headache": "No headache"
        },
        "medical_history": "Type 2 diabetes, high cholesterol",
        "medications": "Metformin, Atorvastatin",
        "allergies": "No known allergies",
        "emotional_state": "worried, in severe pain",
        "speaking_style": "short, strained answers"
    },
    "appendicitis_female_65_h": {
        "profile_label": "Female 65 - Appendicitis",
        "name": "Carol",
        "age": 65,
        "age_group": "61-70",
        "gender": "Female",
        "condition": "appendicitis",
        "hidden_diagnosis": "Appendicitis",
        "main_complaint": "abdominal pain",
        "location": "right lower side",
        "onset": "started 3 days ago, worsening",
        "severity": "6 out of 10",
        "character": "dull then sharp pain",
        "associated_symptoms": {
            "nausea": "I feel sick",
            "vomiting": "I've been sick once",
            "fever": "I feel feverish",
            "loss_of_appetite": "I don't want to eat",
            "referred_pain": "Started around my belly button"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "headache": "No headache"
        },
        "medical_history": "Arthritis, high blood pressure",
        "medications": "Amlodipine, Ibuprofen",
        "allergies": "No known allergies",
        "emotional_state": "worried, in pain",
        "speaking_style": "slow, pained answers"
    },
    "appendicitis_male_42_i": {
        "profile_label": "Male 42 - Appendicitis",
        "name": "Gary",
        "age": 42,
        "age_group": "41-50",
        "gender": "Male",
        "condition": "appendicitis",
        "hidden_diagnosis": "Appendicitis",
        "main_complaint": "severe stomach pain",
        "location": "right lower abdomen",
        "onset": "started yesterday evening",
        "severity": "8 out of 10",
        "character": "sharp, stabbing",
        "associated_symptoms": {
            "nausea": "I feel sick",
            "vomiting": "I've been sick",
            "fever": "I have a temperature",
            "loss_of_appetite": "I haven't eaten all day",
            "referred_pain": "Pain moved to my right side"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "headache": "No headache"
        },
        "medical_history": "Healthy, occasional back pain",
        "medications": "None",
        "allergies": "No known allergies",
        "emotional_state": "worried, in severe pain",
        "speaking_style": "short, strained answers"
    },
    "appendicitis_female_48_j": {
        "profile_label": "Female 48 - Appendicitis",
        "name": "Donna",
        "age": 48,
        "age_group": "41-50",
        "gender": "Female",
        "condition": "appendicitis",
        "hidden_diagnosis": "Appendicitis",
        "main_complaint": "abdominal pain and sickness",
        "location": "right lower side",
        "onset": "started this morning, getting worse",
        "severity": "7 out of 10",
        "character": "sharp, cramping pain",
        "associated_symptoms": {
            "nausea": "I feel very sick",
            "vomiting": "I've vomited twice",
            "fever": "I feel feverish",
            "loss_of_appetite": "I don't want to eat",
            "referred_pain": "Started near my belly button"
        },
        "negative_symptoms": {
            "chest_pain": "No chest pain",
            "cough": "No cough",
            "headache": "No headache"
        },
        "medical_history": "Migraines, healthy otherwise",
        "medications": "Paracetamol",
        "allergies": "No known allergies",
        "emotional_state": "worried and uncomfortable",
        "speaking_style": "brief, pained answers"
    }
}


DEFAULT_PROFILE_KEY = "sah_female_18_30_a"


def get_profile_names():
    return {
        key: value["profile_label"]
        for key, value in PATIENT_PROFILES.items()
    }


def get_patient_state(profile_key):
    return PATIENT_PROFILES.get(
        profile_key,
        PATIENT_PROFILES[DEFAULT_PROFILE_KEY]
    )


def get_profiles_by_condition(condition):
    """Get all profile keys for a specific condition"""
    return [
        key for key, profile in PATIENT_PROFILES.items()
        if profile.get("condition") == condition
    ]


def get_random_profile_by_condition(condition):
    """Get a random profile for a specific condition"""
    import random
    profiles = get_profiles_by_condition(condition)
    if not profiles:
        return DEFAULT_PROFILE_KEY
    return random.choice(profiles)