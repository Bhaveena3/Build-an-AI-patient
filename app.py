# app.py
import random
import time
import streamlit as st
import streamlit.components.v1 as components

from config import (
    MAX_QUESTIONS, GROQ_MODEL,
    DID_API_KEY, DID_SOURCE_IMAGE_FEMALE, DID_SOURCE_IMAGE_MALE,
)
from patient_state import (
    get_profile_names, get_patient_state, 
    get_profiles_by_condition, get_random_profile_by_condition,
    DEFAULT_PROFILE_KEY
)
from patient_engine import run_patient_engine
from avatar import animated_avatar
import time
from did_provider import create_talk, fetch_talk
from avatar_faces import get_face, describe_bucket
from database import init_db, save_chatbot_interaction


def _render_talking_avatar(video_url, poster_url, height=500):
    """Render the D-ID clip as a seamless avatar (no video-player chrome).

    The still face shows by default; the clip autoplays with no controls and
    reverts to the still face when it ends, so it never looks like a video.
    """
    html = f"""
    <div style="position:relative;width:100%;height:{height}px;border-radius:16px;overflow:hidden;background:#eef2fb;">
      <img id="still" src="{poster_url}"
           style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;" />
      <video id="vid" src="{video_url}" playsinline
             style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:none;"></video>
      <button id="play" title="Play"
              style="display:none;position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);
                     width:64px;height:64px;border-radius:50%;border:none;background:rgba(0,0,0,.55);
                     color:#fff;font-size:22px;cursor:pointer;">&#9654;</button>
    </div>
    <script>
      (function() {{
        var vid = document.getElementById('vid');
        var still = document.getElementById('still');
        var play = document.getElementById('play');
        function showStill() {{ vid.style.display='none'; still.style.display='block'; play.style.display='none'; }}
        function showVid() {{ still.style.display='none'; vid.style.display='block'; play.style.display='none'; }}
        vid.addEventListener('ended', showStill);
        play.addEventListener('click', function() {{ showVid(); vid.currentTime=0; vid.play(); }});
        // try to autoplay with sound; if the browser blocks it, offer a tap-to-play
        showVid();
        var p = vid.play();
        if (p && p.catch) {{ p.catch(function() {{ showStill(); play.style.display='block'; }}); }}
      }})();
    </script>
    """
    components.html(html, height=height + 8)

try:
    from streamlit_mic_recorder import speech_to_text
    MIC_AVAILABLE = True
except ModuleNotFoundError:
    MIC_AVAILABLE = False


init_db()

st.set_page_config(
    page_title="AI Patient Avatar",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Define conditions
CONDITIONS = ["angina", "copd", "sah", "appendicitis"]
CONDITION_LABELS = {
    "angina": "Angina (Chest Pain)",
    "copd": "COPD (Chronic Cough/Wheeze)",
    "sah": "Subarachnoid Haemorrhage (Severe Headache)",
    "appendicitis": "Appendicitis (Abdominal Pain)"
}

profile_options = get_profile_names()
profile_keys = list(profile_options.keys())

# Initialize session state
if "selected_profile_key" not in st.session_state:
    st.session_state.selected_profile_key = random.choice(profile_keys)

if "selected_condition" not in st.session_state:
    st.session_state.selected_condition = "sah"

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "question_count" not in st.session_state:
    st.session_state.question_count = 0

if "avatar_animation" not in st.session_state:
    st.session_state.avatar_animation = "worried"

if "spoken_count" not in st.session_state:
    st.session_state.spoken_count = 0

if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()

if "show_hidden_context" not in st.session_state:
    st.session_state.show_hidden_context = True

if "last_voice_question" not in st.session_state:
    st.session_state.last_voice_question = ""

if "input_key" not in st.session_state:
    st.session_state.input_key = 0


def reset_chat():
    st.session_state.chat_history = []
    st.session_state.question_count = 0
    st.session_state.avatar_animation = "worried"
    st.session_state.spoken_count = 0
    st.session_state.start_time = time.time()
    st.session_state.input_key += 1


def new_patient():
    condition = st.session_state.selected_condition
    profile_key = get_random_profile_by_condition(condition)
    st.session_state.selected_profile_key = profile_key
    reset_chat()


def move_to_random_profile():
    condition = st.session_state.selected_condition
    current_key = st.session_state.selected_profile_key
    profiles = get_profiles_by_condition(condition)
    
    # Get a different profile
    available = [p for p in profiles if p != current_key]
    if available:
        new_key = random.choice(available)
    else:
        new_key = random.choice(profiles)
    
    st.session_state.selected_profile_key = new_key
    reset_chat()


def filter_profiles_by_condition(condition):
    """Get all profile keys for a condition"""
    return get_profiles_by_condition(condition)


def get_condition_counts():
    """Get count of profiles per condition"""
    counts = {}
    for condition in CONDITIONS:
        counts[condition] = len(get_profiles_by_condition(condition))
    return counts


def speak_text(text, gender="Female"):
    safe = (
        text.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("'", "\\'")
        .replace("\n", " ")
    )

    pitch = 1.15 if gender.lower() == "female" else 0.85

    components.html(
        f"""
        <script>
        const msg = new SpeechSynthesisUtterance("{safe}");
        msg.lang = "en-GB";
        msg.rate = 0.9;
        msg.pitch = {pitch};
        msg.volume = 1;
        window.speechSynthesis.cancel();
        setTimeout(() => window.speechSynthesis.speak(msg), 250);
        </script>
        """,
        height=0
    )


def speak_latest_response(patient_state):
    if not st.session_state.chat_history:
        return

    if st.session_state.spoken_count == len(st.session_state.chat_history):
        return

    text = st.session_state.chat_history[-1]["response"]
    speak_text(text, patient_state.get("gender", "Female"))
    st.session_state.spoken_count = len(st.session_state.chat_history)


def handle_question(question, patient_state):
    history = "\n".join(
        [
            f"Doctor: {c['question']}\nPatient: {c['response']}"
            for c in st.session_state.chat_history[-5:]
        ]
    )

    result = run_patient_engine(
        question=question,
        conversation_history=history,
        patient_state=patient_state
    )

    st.session_state.chat_history.append({
        "question": question,
        "response": result["patient_response"],
        "facial_response": result["facial_response"],
        "body_language": result["body_language"],
        "emotion": result["emotion"],
        "animation": result["animation"]
    })

    save_chatbot_interaction(
        question=question,
        patient_response=result["patient_response"],
        facial_response=result["facial_response"],
        body_language=result["body_language"]
    )

    st.session_state.question_count += 1
    st.session_state.avatar_animation = result["animation"]
    st.session_state.input_key += 1  # Clear the input


# Get current patient state
patient_state = get_patient_state(st.session_state.selected_profile_key)

# CSS Styles
st.markdown("""
<style>
    /* ===== General Layout ===== */
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 1rem;
        max-width: 1500px;
    }

    header {
        visibility: hidden;
    }

    /* ===== Top Bar ===== */
    .topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding-bottom: 18px;
        border-bottom: 1px solid #e5e7eb;
        margin-bottom: 28px;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 14px;
    }

    .logo {
        width: 52px;
        height: 52px;
        border-radius: 14px;
        background: linear-gradient(135deg, #2563eb, #6d28d9);
        color: white;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 28px;
        font-weight: 900;
    }

    .title {
        font-size: 26px;
        font-weight: 800;
        color: #101828;
        margin: 0;
    }

    .subtitle {
        color: #667085;
        margin-top: -2px;
        font-size: 14px;
    }

    /* ===== Cards ===== */
    .card {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 16px;
        padding: 18px;
        box-shadow: 0 8px 24px rgba(15,23,42,0.04);
        margin-bottom: 18px;
    }

    .section-title {
        font-size: 14px;
        font-weight: 800;
        color: #172554;
        text-transform: uppercase;
        margin-bottom: 16px;
        letter-spacing: 0.5px;
    }

    .profile-label {
        font-size: 12px;
        font-weight: 700;
        color: #1e3a8a;
        margin-top: 14px;
        text-transform: uppercase;
        letter-spacing: 0.3px;
    }

    .profile-value {
        font-size: 14px;
        font-weight: 600;
        color: #0f172a;
        margin-bottom: 10px;
    }

    .status-pill {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 8px 16px;
        border-radius: 999px;
        background: #e8f8ef;
        color: #087443;
        font-weight: 700;
        font-size: 13px;
    }

    .metric-box {
        background: #f8fafc;
        border-radius: 12px;
        padding: 12px;
        min-height: 72px;
        border: 1px solid #f1f5f9;
    }

    .metric-title {
        color: #64748b;
        font-size: 11px;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.3px;
    }

    .metric-value {
        margin-top: 6px;
        color: #0f172a;
        font-size: 13px;
        font-weight: 600;
    }

    /* ===== Chat Styles ===== */
    .chat-container {
        background: #ffffff;
        border-radius: 16px;
        border: 1px solid #e5e7eb;
        overflow: hidden;
        margin-bottom: 8px;
    }
    
    .chat-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 14px 20px;
        background: #f8fafc;
        border-bottom: 1px solid #e5e7eb;
    }
    
    .chat-header-left {
        display: flex;
        align-items: center;
        gap: 12px;
    }
    
    .chat-icon {
        font-size: 20px;
    }
    
    .chat-title {
        font-weight: 700;
        font-size: 16px;
        color: #0f172a;
    }
    
    .chat-badge {
        background: #22c55e;
        color: white;
        font-size: 10px;
        font-weight: 700;
        padding: 2px 12px;
        border-radius: 12px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        animation: pulse-badge 2s ease-in-out infinite;
    }
    
    @keyframes pulse-badge {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.6; }
    }
    
    .chat-count {
        font-size: 13px;
        color: #64748b;
        font-weight: 500;
    }
    
    .chat-messages {
        max-height: 480px;
        overflow-y: auto;
        padding: 16px 20px;
        background: #ffffff;
    }
    
    .chat-messages::-webkit-scrollbar {
        width: 4px;
    }
    
    .chat-messages::-webkit-scrollbar-track {
        background: #f1f5f9;
        border-radius: 10px;
    }
    
    .chat-messages::-webkit-scrollbar-thumb {
        background: #cbd5e1;
        border-radius: 10px;
    }
    
    .chat-empty {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 40px 20px;
        text-align: center;
    }
    
    .chat-empty-icon {
        font-size: 48px;
        margin-bottom: 12px;
    }
    
    .chat-empty-text {
        font-size: 16px;
        color: #475569;
        font-weight: 500;
    }
    
    .chat-empty-hint {
        font-size: 14px;
        color: #94a3b8;
        margin-top: 8px;
        font-style: italic;
    }
    
    /* ===== Message Bubbles ===== */
    .message-wrapper {
        display: flex;
        gap: 12px;
        margin-bottom: 16px;
        animation: fadeInMessage 0.3s ease-out;
    }
    
    @keyframes fadeInMessage {
        from { opacity: 0; transform: translateY(8px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .message-wrapper.doctor-message {
        justify-content: flex-end;
    }
    
    .message-wrapper.patient-message {
        justify-content: flex-start;
    }
    
    .message-avatar {
        width: 36px;
        height: 36px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 18px;
        flex-shrink: 0;
    }
    
    .doctor-avatar {
        background: #eff6ff;
        border: 2px solid #bfdbfe;
        order: 2;
    }
    
    .patient-avatar {
        background: #ecfdf5;
        border: 2px solid #bbf7d0;
    }
    
    .message-content {
        max-width: 75%;
        display: flex;
        flex-direction: column;
    }
    
    .doctor-message .message-content {
        align-items: flex-end;
    }
    
    .patient-message .message-content {
        align-items: flex-start;
    }
    
    .message-sender {
        font-size: 12px;
        font-weight: 600;
        color: #64748b;
        margin-bottom: 4px;
        padding: 0 4px;
    }
    
    .message-bubble {
        padding: 12px 16px;
        border-radius: 14px;
        font-size: 14px;
        line-height: 1.6;
        word-wrap: break-word;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    
    .doctor-bubble {
        background: #eff6ff;
        border: 1px solid #bfdbfe;
        color: #1e3a8a;
        border-bottom-right-radius: 4px;
    }
    
    .patient-bubble {
        background: #ecfdf5;
        border: 1px solid #bbf7d0;
        color: #065f46;
        border-bottom-left-radius: 4px;
    }
    
    .message-meta {
        display: flex;
        gap: 8px;
        margin-top: 6px;
        flex-wrap: wrap;
    }
    
    .meta-tag {
        font-size: 11px;
        color: #64748b;
        background: #f1f5f9;
        padding: 2px 10px;
        border-radius: 12px;
        font-weight: 500;
    }

    /* ===== Input Section - IMPROVED ===== */
    .input-section {
        padding: 12px 0 8px 0;
    }
    
    .input-section-label {
        font-weight: 600;
        font-size: 14px;
        color: #0f172a;
        margin-bottom: 10px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    
    /* Hide Streamlit's default label */
    .stTextInput > label {
        display: none !important;
    }
    
    /* Clean input with rounded corners */
    div[data-testid="stTextInput"] {
        margin: 0;
    }
    
    div[data-testid="stTextInput"] input {
        border-radius: 12px !important;
        height: 48px !important;
        border: 2px solid #e5e7eb !important;
        padding: 0 16px !important;
        font-size: 14px !important;
        background: white !important;
        transition: all 0.2s ease !important;
    }
    
    div[data-testid="stTextInput"] input:focus {
        border-color: #2563eb !important;
        box-shadow: 0 0 0 3px rgba(37,99,235,0.1) !important;
        outline: none !important;
    }
    
    div[data-testid="stTextInput"] input::placeholder {
        color: #94a3b8;
    }
    
    /* Clean buttons */
    .stButton button {
        border-radius: 12px !important;
        height: 48px !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        transition: all 0.2s ease !important;
        border: none !important;
        cursor: pointer !important;
    }
    
    .stButton button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    }
    
    .stButton button:active {
        transform: translateY(0px);
    }
    
    /* Send button specific */
    .send-btn button {
        background: #2563eb !important;
        color: white !important;
    }
    
    .send-btn button:hover {
        background: #1d4ed8 !important;
    }
    
    .send-btn button:disabled {
        background: #93c5fd !important;
        cursor: not-allowed !important;
    }
    
    /* Voice button */
    .voice-btn button {
        background: #f1f5f9 !important;
        color: #1e293b !important;
        font-size: 18px !important;
    }
    
    .voice-btn button:hover {
        background: #e2e8f0 !important;
    }
    
    .voice-btn button:disabled {
        opacity: 0.5;
        cursor: not-allowed !important;
    }
    
    /* ===== Branch Cards ===== */
    .branch-card {
        border: 1px solid #e5e7eb;
        border-radius: 14px;
        padding: 16px;
        min-height: 82px;
        background: #ffffff;
        transition: all 0.2s;
    }
    
    .branch-card:hover {
        border-color: #94a3b8;
        box-shadow: 0 4px 12px rgba(0,0,0,0.04);
    }
    
    .branch-title {
        font-weight: 700;
        color: #1e3a8a;
        font-size: 13px;
    }
    
    .branch-text {
        color: #64748b;
        font-size: 12px;
        margin-top: 4px;
    }

    /* ===== Hidden Box ===== */
    .hidden-box {
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 16px;
        padding: 20px;
        margin-top: 16px;
    }

    .danger {
        color: #dc2626;
        font-weight: 800;
    }

    /* ===== Disclaimer ===== */
    .disclaimer {
        background: #fff7ed;
        border: 1px solid #fed7aa;
        color: #92400e;
        padding: 14px 18px;
        border-radius: 12px;
        font-size: 13px;
        margin-top: 18px;
    }
    
    /* ===== Condition Tags ===== */
    .condition-tag {
        display: inline-block;
        padding: 4px 14px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        margin-bottom: 10px;
    }
    
    .condition-angina { background: #fdedec; color: #c0392b; }
    .condition-copd { background: #ebf5fb; color: #2471a3; }
    .condition-sah { background: #f4ecf7; color: #6c3483; }
    .condition-appendicitis { background: #fef9e7; color: #d4ac0d; }
    
    .profile-count {
        font-size: 12px;
        color: #64748b;
        margin-left: 8px;
    }

    /* Hide Streamlit's default warning */
    .stAlert {
        padding: 8px 12px;
        font-size: 13px;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# TOP BAR
# ============================================
top_left, top_right = st.columns([5, 2])

with top_left:
    st.markdown("""
    <div class="brand">
        <div class="logo">♥</div>
        <div>
            <div class="title">AI Patient Avatar</div>
            <div class="subtitle">Medical Consultation Simulator</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with top_right:
    b1, b2 = st.columns(2)
    with b1:
        if st.button("↻ Reset Chat", use_container_width=True):
            reset_chat()
            st.rerun()
    with b2:
        if st.button("♙ New Patient", use_container_width=True):
            new_patient()
            st.rerun()

# ============================================
# MAIN LAYOUT
# ============================================
left, centre, right = st.columns([1.05, 2.15, 1.5])

# ============================================
# LEFT COLUMN - Patient Selection & Profile
# ============================================
with left:
    # Patient Selection
    st.markdown('<div class="card"><div class="section-title">Patient Selection</div>', unsafe_allow_html=True)
    
    # Condition selection
    selected_condition = st.selectbox(
        "Select Condition",
        CONDITIONS,
        format_func=lambda x: CONDITION_LABELS.get(x, x),
        index=CONDITIONS.index(st.session_state.selected_condition)
    )
    
    if selected_condition != st.session_state.selected_condition:
        st.session_state.selected_condition = selected_condition
        new_patient()
        st.rerun()
    
    # Show profile count for selected condition
    condition_profiles = get_profiles_by_condition(selected_condition)
    st.caption(f"{len(condition_profiles)} profiles available for this condition")
    
    # Random patient button
    if st.button("🎲 Random Patient", use_container_width=True):
        new_patient()
        st.rerun()
    
    # Manual selection
    st.caption("— or select manually —")
    
    filtered_keys = [k for k in profile_keys if k in condition_profiles]
    if filtered_keys:
        selected = st.selectbox(
            "Choose patient",
            filtered_keys,
            format_func=lambda x: profile_options.get(x, x),
            index=filtered_keys.index(st.session_state.selected_profile_key) 
                if st.session_state.selected_profile_key in filtered_keys else 0
        )
        if selected != st.session_state.selected_profile_key:
            st.session_state.selected_profile_key = selected
            reset_chat()
            st.rerun()
    else:
        st.warning("No profiles available for this condition.")
    
    st.markdown("</div>", unsafe_allow_html=True)

    # Patient Profile
    st.markdown('<div class="card"><div class="section-title">Patient Profile</div>', unsafe_allow_html=True)
    
    condition = patient_state.get("condition", "unknown")
    condition_class = f"condition-{condition}" if condition in CONDITIONS else "condition-sah"
    
    st.markdown(f"""
    <div class="condition-tag {condition_class}">
        {CONDITION_LABELS.get(condition, condition)}
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f'<div class="profile-label">Name</div><div class="profile-value">{patient_state.get("name")}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="profile-label">Age</div><div class="profile-value">{patient_state.get("age")} years</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="profile-label">Gender</div><div class="profile-value">{patient_state.get("gender")}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="profile-label">Main Complaint</div><div class="profile-value">{patient_state.get("main_complaint")}</div>', unsafe_allow_html=True)

    with st.expander("View Full Profile"):
        st.write("**Medical history:**", patient_state.get("medical_history"))
        st.write("**Medications:**", patient_state.get("medications"))
        st.write("**Allergies:**", patient_state.get("allergies"))

    st.markdown("</div>", unsafe_allow_html=True)

# ============================================
# CENTRE COLUMN - Avatar
# ============================================
with centre:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    c_head1, c_head2 = st.columns([3, 1])
    with c_head1:
        st.markdown('<div class="section-title">Patient Avatar</div>', unsafe_allow_html=True)
    with c_head2:
        st.markdown('<div class="status-pill">● Photoreal</div>', unsafe_allow_html=True)

    latest = st.session_state.chat_history[-1] if st.session_state.chat_history else {}
    gender = patient_state.get("gender", "Female")
    # Persona differentiation: choose the face by BOTH gender and age band.
    source_face = get_face(
        gender=gender,
        age=patient_state.get("age"),
        age_group=patient_state.get("age_group"),
    )
    st.caption(
        "Avatar profile — "
        + describe_bucket(gender, patient_state.get("age"), patient_state.get("age_group"))
    )

    # Cost control: turn generation off to save D-ID credits.
    use_photoreal = st.checkbox(
        "Photoreal avatar (uses D-ID credits)", value=True, key="use_photoreal"
    )

    # --- Photoreal video state machine (auto-polling) ---
    # Create the D-ID talk once (cached as talk_id), then fetch its status once per
    # run and AUTO-RERUN while it renders, so the video appears on its own instead
    # of needing a manual click. Nothing is thrown away; a slow trial render just
    # takes a few cycles.
    AUTO_POLL_MAX = 6    # auto-cycles before requiring a manual click (~12s total)
    POLL_GAP = 2

    if (
        use_photoreal
        and DID_API_KEY
        and st.session_state.chat_history
        and latest.get("response")
        and not latest.get("video_url")
    ):
        # create once
        if not latest.get("talk_id") and not latest.get("video_error"):
            try:
                latest["talk_id"] = create_talk(
                    text=latest["response"],
                    source_url=source_face,
                    api_key=DID_API_KEY,
                    gender=gender,
                )
            except Exception as e:
                latest["video_error"] = str(e)

        # one status check this run
        if latest.get("talk_id") and not latest.get("video_error"):
            try:
                info = fetch_talk(latest["talk_id"], DID_API_KEY)
                if info.get("result_url"):
                    latest["video_url"] = info["result_url"]
                elif info.get("status") in ("error", "rejected"):
                    latest["video_error"] = str(info.get("error") or info.get("raw"))
            except Exception as e:
                latest["video_error"] = str(e)

    pending = bool(
        use_photoreal and DID_API_KEY and latest.get("talk_id")
        and not latest.get("video_url") and not latest.get("video_error")
    )

    # --- Status line (above the avatar so it's always visible) ---
    if use_photoreal and not DID_API_KEY:
        st.info("No DID_API_KEY set — showing a static image. Add it to .env for the talking avatar.")
    elif latest.get("video_error"):
        st.warning(f"Avatar video unavailable — {latest['video_error']}")
        if st.button("↻ Try again", key="did_retry"):
            for k in ("talk_id", "video_error", "poll_attempts"):
                latest.pop(k, None)
            st.rerun()
    elif pending:
        secs = latest.get("poll_attempts", 0) * POLL_GAP
        st.info(f"🎬 Rendering the talking avatar on D-ID… ({secs}s — trial renders can take 30-60s)")

    # --- Media (seamless talking avatar — not a video player) ---
    if latest.get("video_url"):
        _render_talking_avatar(latest["video_url"], source_face)
    else:
        st.image(source_face, use_container_width=True)

    # --- Auto-poll: re-run until the render is ready (bounded) ---
    if pending:
        attempts = latest.get("poll_attempts", 0)
        if attempts < AUTO_POLL_MAX:
            latest["poll_attempts"] = attempts + 1
            time.sleep(POLL_GAP)
            st.rerun()
        elif st.button("🔄 Still rendering — check again", key="did_check"):
            latest["poll_attempts"] = 0
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# ============================================
# RIGHT COLUMN - Chat
# ============================================
with right:
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)
    
    # Chat header with status
    st.markdown("""
    <div class="chat-header">
        <div class="chat-header-left">
            <span class="chat-icon">💬</span>
            <span class="chat-title">Consultation</span>
            <span class="chat-badge">Live</span>
        </div>
        <div class="chat-header-right">
            <span class="chat-count">{}</span>
        </div>
    </div>
    """.format(f"{st.session_state.question_count} questions"), unsafe_allow_html=True)
    
    # Chat messages container with scroll
    st.markdown('<div class="chat-messages">', unsafe_allow_html=True)
    
    # Display chat history
    if not st.session_state.chat_history:
        st.markdown("""
        <div class="chat-empty">
            <div class="chat-empty-icon">💡</div>
            <div class="chat-empty-text">Ask the patient a medical question to start the consultation.</div>
            <div class="chat-empty-hint">Try: "What brings you here today?"</div>
        </div>
        """, unsafe_allow_html=True)
    
    for chat in st.session_state.chat_history:
        # Doctor message
        st.markdown(
            f"""
            <div class="message-wrapper doctor-message">
                <div class="message-avatar doctor-avatar">👨‍⚕️</div>
                <div class="message-content">
                    <div class="message-sender">You</div>
                    <div class="message-bubble doctor-bubble">{chat['question']}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Patient message
        patient_name = patient_state.get("name", "Patient")
        emotion = chat.get('emotion', 'Neutral')
        body_lang = chat.get('body_language', '')
        
        st.markdown(
            f"""
            <div class="message-wrapper patient-message">
                <div class="message-avatar patient-avatar">🧑‍⚕️</div>
                <div class="message-content">
                    <div class="message-sender">{patient_name}</div>
                    <div class="message-bubble patient-bubble">{chat['response']}</div>
                    <div class="message-meta">
                        <span class="meta-tag">😊 {emotion}</span>
                        <span class="meta-tag">💭 {body_lang}</span>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    st.markdown('</div>', unsafe_allow_html=True)  # Close chat-messages
    
    # (Audio now comes from the photoreal avatar video in the centre column.)
    
    st.markdown('</div>', unsafe_allow_html=True)  # Close chat-container
    st.divider()
    
    # Check if consultation is complete
    if st.session_state.question_count >= MAX_QUESTIONS:
        st.warning(f"🏁 Consultation complete. Maximum {MAX_QUESTIONS} questions reached.")
        if st.button("▶️ Next Random Patient", use_container_width=True):
            move_to_random_profile()
            st.rerun()
        st.stop()
    
    # ============================================
    # IMPROVED INPUT SECTION - Clean & Functional
    # ============================================
    st.markdown("""
    <div class="input-section">
        <div class="input-section-label">❓ Ask the patient</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Create rows for input
    input_row = st.columns([5, 1, 1])
    
    with input_row[0]:
        # Use a unique key that gets incremented to clear the input
        question_key = f"question_input_{st.session_state.input_key}"
        typed_question = st.text_input(
            "Ask the patient",
            placeholder="Type your question and press Enter...",
            label_visibility="collapsed",
            key=question_key,
            on_change=None
        )
    
    with input_row[1]:
        # Voice button
        if MIC_AVAILABLE:
            try:
                voice_question = speech_to_text(
                    language="en",
                    start_prompt="🎤",
                    stop_prompt="⏹️",
                    just_once=True,
                    use_container_width=True,
                    key=f"voice_input_{st.session_state.input_key}"
                )
                if voice_question and voice_question != st.session_state.last_voice_question:
                    st.session_state.last_voice_question = voice_question
                    handle_question(voice_question, patient_state)
                    st.rerun()
            except Exception as e:
                st.error(f"Voice error: {e}")
        else:
            st.button(
                "🎤",
                disabled=True,
                use_container_width=True,
                help="Voice input not available"
            )
    
    with input_row[2]:
        # Send button
        send_clicked = st.button(
            "➤",
            use_container_width=True,
            key=f"send_btn_{st.session_state.input_key}"
        )
    
    # Handle send button click OR Enter key press
    if send_clicked or (typed_question and typed_question.strip()):
        # Check if Enter was pressed (Streamlit handles this via form submission)
        if typed_question and typed_question.strip():
            # Only process if we haven't already processed this question
            if not hasattr(st.session_state, 'last_question') or st.session_state.last_question != typed_question:
                st.session_state.last_question = typed_question
                handle_question(typed_question.strip(), patient_state)
                st.rerun()
    
    # Caption for voice input
    if not MIC_AVAILABLE:
        st.caption(
            "💡 Install streamlit-mic-recorder for voice input: "
            "`pip install streamlit-mic-recorder`"
        )
    else:
        st.caption("💡 Press Enter or click Send to submit your question")

# ============================================
# HIDDEN CONTEXT
# ============================================
st.markdown('<div class="hidden-box">', unsafe_allow_html=True)
hide1, hide2 = st.columns([8, 1])
with hide1:
    st.markdown('<div class="section-title">Medical Context — Hidden From Doctor</div>', unsafe_allow_html=True)
with hide2:
    if st.button("👁"):
        st.session_state.show_hidden_context = not st.session_state.show_hidden_context
        st.rerun()

if st.session_state.show_hidden_context:
    h1, h2, h3, h4 = st.columns(4)

    with h1:
        st.markdown(f"**Hidden Diagnosis**  \n<span class='danger'>{patient_state.get('hidden_diagnosis')}</span>", unsafe_allow_html=True)
    with h2:
        st.markdown(f"**Onset**  \n{patient_state.get('onset')}")
    with h3:
        st.markdown(f"**Severity**  \n{patient_state.get('severity')}")
    with h4:
        symptoms = ", ".join(patient_state.get("associated_symptoms", {}).keys())
        st.markdown(f"**Associated Symptoms**  \n{symptoms}")

    h5, h6, h7, h8 = st.columns(4)

    with h5:
        negatives = ", ".join(patient_state.get("negative_symptoms", {}).keys())
        st.markdown(f"**Negative Symptoms**  \n{negatives}")
    with h6:
        st.markdown(f"**Medical History**  \n{patient_state.get('medical_history')}")
    with h7:
        st.markdown(f"**Medications**  \n{patient_state.get('medications')}")
    with h8:
        st.markdown(f"**Emotional State**  \n{patient_state.get('emotional_state')}")
else:
    st.info("🔒 Hidden clinical context is currently hidden. Click the 👁 button to reveal.")

st.markdown("</div>", unsafe_allow_html=True)

# ============================================