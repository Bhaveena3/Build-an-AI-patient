# patient_engine.py
import random
import json
import re
from llm_provider import generate_response


IRRELEVANT_WORDS = [
    "weather", "sport", "football", "movie", "film", "music", "song",
    "food", "holiday", "politics", "joke", "game", "celebrity",
    "favorite", "favourite", "tv", "hobby", "entertainment", "icecream",
    "ice cream", "chocolate", "candy", "sweet"
]


def is_irrelevant_question(question):
    q = question.lower()
    return any(word in q for word in IRRELEVANT_WORDS)


def clean_response(text):
    """Clean the response text by removing stage directions and unnecessary tags"""
    if not text:
        return "I'm not sure how to answer that, doctor."
    
    # Remove common stage directions/descriptors
    patterns = [
        r'\([^)]*\)',  # Remove anything in parentheses
        r'\[[^\]]*\]',  # Remove anything in brackets
        r'<[^>]*>',     # Remove anything in angle brackets
        r'\*[^*]*\*',   # Remove anything in asterisks
        r'_([^_]+)_',   # Remove underscores
    ]
    
    for pattern in patterns:
        text = re.sub(pattern, '', text)
    
    # Remove common prefixes
    prefixes = ["Patient:", "Doctor:", "Patient says:", "I say:", "Response:"]
    for prefix in prefixes:
        text = text.replace(prefix, "")
    
    # Remove descriptive words at start (but keep the rest)
    text = re.sub(r'^(panting|breathing|sighing|coughing|pausing|thinking|sighs|coughs|wheezes|gasps|chuckles)\s*', '', text, flags=re.IGNORECASE)
    
    # Remove ellipsis
    text = text.replace('...', '')
    
    # Clean up multiple spaces and fix spacing
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    
    # Capitalize first letter
    if text and len(text) > 1:
        text = text[0].upper() + text[1:]
    
    # Ensure proper sentence ending
    if text and text[-1] not in '.!?':
        text = text + '.'
    
    # Remove any remaining multiple spaces
    text = re.sub(r'\s+', ' ', text)
    
    return text.strip()


def detect_reaction(question, response, patient_state):
    """Detect appropriate reactions based on the conversation using LLM"""
    
    # Use LLM to detect the appropriate reaction with cleaner output
    reaction_prompt = f"""
Analyze the following medical conversation and determine the patient's reaction.

Patient condition: {patient_state.get('condition', 'unknown')}
Main complaint: {patient_state.get('main_complaint', 'unknown')}

Doctor's question: {question}
Patient's response: {response}

Based on this, what is the patient's:
1. Animation (choose from: worried, pain, confused, nauseous, light_sensitive, neck_stiff, speaking, idle)
2. Facial response (brief description, max 4 words, NO parentheses or stage directions)
3. Body language (brief description, max 4 words, NO parentheses or stage directions)
4. Emotion (single word, e.g., Anxious, Confused, Frustrated, Worried, Pain, Distressed)

Return ONLY valid JSON:
{{"animation": "worried", "facial_response": "Worried expression", "body_language": "Sitting tense", "emotion": "Anxious"}}

IMPORTANT: Keep descriptions clean and professional. NO parentheses, NO stage directions like (panting), NO quotes.
"""
    
    try:
        reaction_response = generate_response(
            prompt=reaction_prompt,
            system_prompt="You are a medical AI assistant analyzing patient reactions. Return only valid JSON with clean descriptions.",
            temperature=0.3,
            max_tokens=100
        )
        
        # Try to parse JSON response
        start = reaction_response.find('{')
        end = reaction_response.rfind('}') + 1
        if start != -1 and end != 0:
            json_str = reaction_response[start:end]
            reaction = json.loads(json_str)
            
            # Clean up the values
            return {
                "animation": reaction.get("animation", "worried").lower(),
                "facial_response": clean_short_text(reaction.get("facial_response", "Worried expression")),
                "body_language": clean_short_text(reaction.get("body_language", "Sitting tense")),
                "emotion": clean_short_text(reaction.get("emotion", "Anxious")).capitalize()
            }
    except Exception as e:
        print("Reaction detection error:", e)
    
    # Fallback reaction based on condition and context
    condition = patient_state.get("condition", "")
    text = f"{question} {response}".lower()
    
    # Detect emotion from response
    emotion = "Anxious"
    if any(word in text for word in ["pain", "hurt", "aching", "severe"]):
        emotion = "In Pain"
    elif any(word in text for word in ["confused", "muddled", "dizzy", "unclear"]):
        emotion = "Confused"
    elif any(word in text for word in ["frustrated", "tired", "exhausted", "drained"]):
        emotion = "Frustrated"
    elif any(word in text for word in ["scared", "worried", "anxious", "nervous"]):
        emotion = "Anxious"
    elif any(word in text for word in ["sick", "nauseous", "vomit"]):
        emotion = "Unwell"
    
    # Get condition-specific reactions
    condition_reactions = {
        "angina": {
            "animation": "pain",
            "facial_response": "Clutching chest",
            "body_language": "Breathing shallowly",
            "emotion": "Worried"
        },
        "copd": {
            "animation": "pain",
            "facial_response": "Wheezing",
            "body_language": "Leaning forward",
            "emotion": "Stressed"
        },
        "sah": {
            "animation": "worried",
            "facial_response": "Worried",
            "body_language": "Sitting tense",
            "emotion": "Anxious"
        },
        "appendicitis": {
            "animation": "pain",
            "facial_response": "Holding abdomen",
            "body_language": "Doubled over",
            "emotion": "In Pain"
        }
    }
    
    if condition in condition_reactions:
        reaction = condition_reactions[condition]
        reaction["emotion"] = emotion
        return reaction
    
    return {
        "animation": "worried",
        "facial_response": "Worried expression",
        "body_language": "Sitting tense",
        "emotion": emotion
    }


def clean_short_text(text):
    """Clean short text descriptions"""
    if not text:
        return "Not specified"
    
    # Remove any parentheses or brackets
    text = re.sub(r'\([^)]*\)', '', text)
    text = re.sub(r'\[[^\]]*\]', '', text)
    
    # Remove any instructions
    text = re.sub(r'\b(breathing|panting|sighing|coughing|pausing)\b.*?$', '', text, flags=re.IGNORECASE)
    
    # Clean up
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    
    # Capitalize first letter
    if text and len(text) > 1:
        text = text[0].upper() + text[1:]
    
    return text[:50]  # Limit length


def run_patient_engine(question, conversation_history, patient_state):
    """Main function to generate patient responses"""
    
    # Build system prompt with clear instructions
    system_prompt = f"""
You are roleplaying as a REAL patient in a medical consultation.

CRITICAL RULES - FOLLOW THESE EXACTLY:
1. You are a real patient, NOT an AI assistant.
2. Never reveal your diagnosis directly.
3. Answer ONLY what the doctor asks - no extra information.
4. NEVER mention symptoms that are not in your profile.
5. Use ONLY the symptoms listed in your profile.
6. Keep responses to 1-3 sentences.
7. Use first person: I, my, me.
8. Be natural and emotional based on your condition.
9. Vary your responses - don't repeat the same answer.
10. Never give medical advice or explain conditions.
11. Do NOT use parentheses, brackets, or stage directions.
12. Do NOT describe your actions (e.g., "I say", "I respond").
13. Respond ONLY with the words you would say as a patient.
14. Use proper spacing and punctuation.

YOUR SYMPTOMS (These are the ONLY symptoms you can mention):
- Main complaint: {patient_state.get('main_complaint')}
- Location: {patient_state.get('location')}
- Onset: {patient_state.get('onset')}
- Severity: {patient_state.get('severity')}
- Character: {patient_state.get('character')}

ASSOCIATED SYMPTOMS (only mention these if directly asked about them):
{patient_state.get('associated_symptoms', 'None specified')}

SYMPTOMS YOU DO NOT HAVE (NEVER mention these under ANY circumstances):
{patient_state.get('negative_symptoms', 'None specified')}

CRITICAL: If you don't have a symptom, NEVER mention it. Stick ONLY to the symptoms listed above.

Your condition: {patient_state.get('condition', 'unknown')}
Your emotional state: {patient_state.get('emotional_state', 'worried')}
Your speaking style: {patient_state.get('speaking_style', 'anxious')}

Remember: Stay in character as a real patient with your specific condition and symptoms.
Format: Respond as a natural patient without any extra tags or descriptions.
Use proper English with spaces between words.
"""

    # Build the prompt
    prompt = f"""
Patient Profile:
- Name: {patient_state.get('name')}
- Age: {patient_state.get('age')}
- Gender: {patient_state.get('gender')}
- Main complaint: {patient_state.get('main_complaint')}
- Medical history: {patient_state.get('medical_history')}
- Medications: {patient_state.get('medications')}
- Allergies: {patient_state.get('allergies')}

Previous conversation (last 5 exchanges):
{conversation_history}

Doctor's question: {question}

Respond as the patient. Remember to:
1. Stay in character
2. Use ONLY your listed symptoms
3. NEVER mention symptoms you don't have
4. Keep it brief and natural (1-3 sentences)
5. Show appropriate emotion for your condition
6. DO NOT use parentheses, brackets, or stage directions
7. DO NOT describe your actions - just speak as the patient
8. Your response should sound like a real patient talking naturally
9. Use proper spacing between words
"""
    
    # Handle irrelevant questions
    if is_irrelevant_question(question):
        irrelevant_prompt = f"""
The doctor asked: "{question}"

This question is not related to your medical condition. You are a patient with {patient_state.get('condition', 'a medical condition')}.

Your response should:
1. Politely redirect the conversation back to your medical concern
2. Mention ONLY your main complaint: {patient_state.get('main_complaint')}
3. NOT mention any other symptoms
4. Show your emotional state: {patient_state.get('emotional_state')}

Respond as the patient in 1-2 sentences.
DO NOT use parentheses, brackets, or stage directions.
Just speak naturally as a patient.
Use proper spacing between words.
"""
        
        try:
            response = generate_response(
                prompt=irrelevant_prompt,
                system_prompt=system_prompt,
                temperature=0.7,
                max_tokens=80
            )
            response = clean_response(response)
        except Exception as e:
            print("Groq error:", e)
            response = f"I'm sorry doctor, I don't think that's related to why I'm here. I came because of my {patient_state.get('main_complaint', 'condition')}."
        
        reaction = {
            "animation": "confused",
            "facial_response": "Confused",
            "body_language": "Looks uneasy",
            "emotion": "Confused"
        }
        
        return {
            "patient_response": response,
            **reaction
        }
    
    # Handle relevant questions
    try:
        response = generate_response(
            prompt=prompt,
            system_prompt=system_prompt,
            temperature=0.85,
            max_tokens=150
        )
        response = clean_response(response)
    except Exception as e:
        print("Groq error:", e)
        # Fallback response based on condition
        condition = patient_state.get("condition", "")
        fallback_responses = {
            "angina": "I'm having this chest pain, doctor. It feels like pressure on my chest.",
            "copd": "I can't stop coughing and I'm having trouble breathing properly.",
            "sah": "I have this terrible headache, doctor. It's the worst I've ever had.",
            "appendicitis": "I have this severe pain in my abdomen, doctor. It's getting worse."
        }
        response = fallback_responses.get(condition, "I really don't feel well, doctor.")
    
    # Detect reaction
    reaction = detect_reaction(question, response, patient_state)
    
    return {
        "patient_response": response,
        **reaction
    }