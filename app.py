import streamlit as st

# ─── Page config (first Streamlit call) ───────────────────────────────
st.set_page_config(
    page_title="Mental Health Support",
    page_icon="🧠",
    layout="wide"  # Set to wide for full-width layout
)

# ─── Add CSS to hide deploy button ───────────────────────────────────
st.markdown("""
    <style>
    /* Hide the deploy button using multiple selectors to ensure it's hidden */
    button[data-testid="stDeployButton"],
    [data-testid="stToolbar"] [data-testid="stDeployButton"],
    .stDeployButton,
    [aria-label="Deploy"],
    header button:first-child,
    header [data-testid="stDeployButton"],
    .main-header button:first-child,
    div[data-testid="stToolbar"] button:first-child,
    .stToolbar button:first-child {
        display: none !important;
        opacity: 0 !important;
        pointer-events: none !important;
        visibility: hidden !important;
    }
    
    /* Additional attempt to hide based on position */
    header button {
        visibility: hidden !important;
    }
    header button[data-testid="stConnectionStatus"] {
        visibility: visible !important;
    }
    </style>
""", unsafe_allow_html=True)

# ─── Initialize session state for Yes/No buttons ───────────────────
# For dropped courses
if "adhd_dropped_classes" not in st.session_state:
    st.session_state.adhd_dropped_classes = None
if "anx_dropped_classes" not in st.session_state:
    st.session_state.anx_dropped_classes = None
if "dep_dropped_classes" not in st.session_state:
    st.session_state.dep_dropped_classes = None
if "pd_dropped_classes" not in st.session_state:
    st.session_state.pd_dropped_classes = None

st.markdown("""
    <style>
    /* Force white text for ALL radio option labels */
    div[data-baseweb="radio"] label span {
        color: #ffffff !important;
        font-weight: 500 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Add CSS to make Download button text always visible
st.markdown("""
    <style>
        button[kind="primary"] {
            color: white !important;
            opacity: 1 !important;
        }
    </style>
""", unsafe_allow_html=True)

# Add CSS for Yes/No buttons for course dropping questions
st.markdown("""
    <style>
        .yes-no-container {
            display: flex;
            gap: 1rem;
        }
        .yes-no-container button {
            background-color: #052c39;
            color: white;
            padding: 0.75rem 1.5rem;
            font-size: 1.1rem;
            border-radius: 8px;
            border: none;
            transition: background-color 0.3s;
            width: 100%;
        }
        .yes-no-container button:hover {
            background-color: #0b5ed7;
        }
        .yes-no-container .selected {
            background-color: #0b5ed7 !important;
        }
    </style>
""", unsafe_allow_html=True)

# ─── Custom CSS for BetterHelp-like styling ───────────────────────────
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Main styling */
    [data-testid="stAppViewContainer"] {
        background-color: #073b4c;
        color: #ffffff;
        font-family: 'Inter', sans-serif;
    }
    
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #052c39;
        padding: 2rem 1rem;
    }
    
    /* Card styling */
    .card {
        background-color: #ffffff;
        border-radius: 15px;
        padding: 30px;
        margin: 10px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        cursor: pointer;
        height: 100%;
        display: flex;
        flex-direction: column;
        color: #073b4c;
    }
    
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.2);
    }
    
    .card-title {
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 10px;
        color: #073b4c;
    }
    
    .card-description {
        font-size: 1rem;
        color: #666;
        margin-bottom: 20px;
    }
    
    .card-icon {
        font-size: 3rem;
        margin-bottom: 20px;
        text-align: center;
        color: #073b4c;
    }
    
    /* Button styling */
    .stButton > button {
        background-color: #073b4c;
        color: white !important;
        border-radius: 30px;
        padding: 10px 25px;
        font-weight: 500;
        border: none;
        width: 100%;
        transition: background-color 0.3s ease;
    }
    
    .stButton > button:hover {
        background-color: #052c39;
        border: none;
    }
    
    /* Assessment container buttons */
    .assessment-container .stButton > button, 
    .assessment-container .stDownloadButton > button {
        background-color: #0d6efd; 
        color: white !important;
        font-weight: 500;
    }
    
    .assessment-container .stButton > button:hover,
    .assessment-container .stDownloadButton > button:hover {
        background-color: #0b5ed7;
    }
    
    /* Chat styling */
    [data-testid="stChatMessage"] {
        background-color: #f0f7fa;
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 10px;
    }
    
    /* Headline and subtitle styling */
    .headline {
        font-size: 3rem;
        font-weight: 700;
        text-align: center;
        margin-top: 2rem;
        margin-bottom: 1rem;
        color: white;
    }
    
    .subtitle {
        font-size: 1.5rem;
        font-weight: 400;
        text-align: center;
        margin-bottom: 3rem;
        color: rgba(255, 255, 255, 0.8);
    }
    
    /* Assessment container styling */
    .assessment-container {
        background-color: #073b4c;
        border-radius: 15px;
        padding: 30px;
        color: #ffffff;
    }
    
    /* Question text styling */
    .assessment-container p, 
    .assessment-container div[data-baseweb="slider"] p,
    .assessment-container div[data-testid="stMarkdown"] p {
        color: #ffffff !important; 
        opacity: 1 !important;
        font-weight: 500;
    }
    
    /* Make slider labels white */
    .assessment-container div[data-baseweb="slider"] div {
        color: #ffffff !important;
    }
    
    /* Override slider text color */
    .assessment-container label {
        color: #ffffff !important;
    }
    
    /* Style slider track */
    .assessment-container div[role="slider"] {
        background-color: #ffffff;
    }
    
    /* Download button styling */
    .assessment-container [data-testid="stDownloadButton"] button {
        color: white !important;
        background-color: #28a745;
        font-weight: 500;
    }
    
    .assessment-container [data-testid="stDownloadButton"] button:hover {
        background-color: #218838;
    }
    
    /* Style text input placeholders */
    .assessment-container input::placeholder {
        color: rgba(255, 255, 255, 0.6) !important;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 20px;
        margin-top: 40px;
        color: rgba(255, 255, 255, 0.7);
        font-size: 0.8rem;
    }
    
    /* Make the chat message input more prominent */
    [data-testid="stChatInput"] {
        border-radius: 30px;
        padding: 10px;
    }
    
    /* Fix radio button label colors */
    .assessment-container [data-testid="stRadio"] label {
        color: #ffffff !important;
    }
    
    /* Ensure radio button text is white when selected or unselected */
    .assessment-container [data-testid="stRadio"] div {
        color: #ffffff !important;
    }
</style>
""", unsafe_allow_html=True)

# ─── Standard imports ──────────────────────────────────────────────────
import os
import re
import io
from datetime import date
from fpdf import FPDF
import time
import pandas as pd
import numpy as np
from sklearn.preprocessing import OneHotEncoder, StandardScaler
import faiss

# NOTE: All OpenAI and email-sending code has been removed for safety.

# ─── Import your TabNet predictors ───────────────────────────────────
from predictors import (
    FEATURES,
    predict_adhd,
    predict_anxiety,
    predict_depression,
    predict_personality
)

# ─── Function to generate mock accommodation letters ───────────────────
def generate_mock_letter(user_name, today, suggestions):
    """Generate a mock accommodation letter without using the OpenAI API"""
    letter = f"""
{today}

Dear Faculty,

This letter is to inform you that {user_name} has been assessed and found to have documented academic needs that qualify for accommodations under university policy. Based on our assessment, we recommend the following accommodations:

"""
    # Add the suggestions as bullet points
    for s in suggestions:
        if s != "Not Applicable":
            letter += f"- {s}\n"
    
    letter += """
We kindly request that you implement these accommodations with compassion and understanding. These accommodations are essential for providing equal access to education and supporting the student's academic success.

If you have any questions or need further clarification, please do not hesitate to contact our office.

Best regards,
Your AI Counselor
"""
    return letter

# ─── Path to your accommodations Excel ────────────────────────────────
EXCEL_PATH = "Final_Complete_Dataset_With_Diagnosis_Accommodations (1).xlsx"

# ─── Build & cache FAISS accommodations index ─────────────────────────
@st.cache_resource
def load_accommodation_index(path: str):
    df = pd.read_excel(path)
    cat_cols = ["Diagnosis", "Severity", "DroppedCourses"]
    num_cols = ["GPA", "Attendance", "AssignmentsMissed"]

    ohe    = OneHotEncoder(sparse_output=False)
    X_cat  = ohe.fit_transform(df[cat_cols])

    scaler = StandardScaler()
    X_num  = scaler.fit_transform(df[num_cols])

    X      = np.hstack([X_cat, X_num]).astype("float32")
    norms  = np.linalg.norm(X, axis=1, keepdims=True)
    X_norm = X / norms

    dim    = X_norm.shape[1]
    index  = faiss.IndexFlatIP(dim)
    index.add(X_norm)

    return {
        "df":             df,
        "ohe":            ohe,
        "scaler":         scaler,
        "index":          index,
        "accommodations": df["Accommodations"].tolist()
    }

# ─── Session State Management ────────────────────────────────────────
# Initialize app state
if "app_mode" not in st.session_state:
    st.session_state.app_mode = "landing_page"  # Start with landing page

# ─── Landing Page Mode ─────────────────────────────────────────────────
if st.session_state.app_mode == "landing_page":
    # Display headline and subtitle
    st.markdown('<h1 class="headline">You deserve to feel supported.</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">What kind of support are you looking for?</p>', unsafe_allow_html=True)
    
    # Create two cards side by side using columns
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="card">
            <div class="card-icon">🧠</div>
            <div class="card-title">Mental Health</div>
            <div class="card-description">Emotional or psychological support</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Get Mental Health Support", key="mental_health_btn"):
            st.session_state.app_mode = "chatbot"
            st.session_state.mode = "🗣️ Chatbot"
            st.rerun()
    
    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-icon">🛠️</div>
            <div class="card-title">Accessibility</div>
            <div class="card-description">Accommodations or services</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Find Accommodations", key="accessibility_btn"):
            st.session_state.app_mode = "accessibility_menu"
            st.rerun()
    
    # Footer
    st.markdown('<div class="footer">Mental Health Support. This is not a substitute for professional medical advice.</div>', unsafe_allow_html=True)
    
# ─── Accessibility Menu Mode ───────────────────────────────────────────
elif st.session_state.app_mode == "accessibility_menu":
    # Back button
    if st.button("← Back to Home", key="back_to_home"):
        st.session_state.app_mode = "landing_page"
        st.rerun()
    
    st.markdown('<h1 class="headline">Accessibility Services</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Select an assessment to find potential accommodations</p>', unsafe_allow_html=True)
    
    # Create assessment cards with columns
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="card">
            <div class="card-icon">🧠</div>
            <div class="card-title">ADHD Assessment</div>
            <div class="card-description">Evaluate symptoms related to attention deficit and hyperactivity</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start ADHD Assessment", key="adhd_btn"):
            st.session_state.app_mode = "assessment"
            st.session_state.mode = "🧠 ADHD Test"
            st.rerun()
        
        st.markdown("""
        <div class="card">
            <div class="card-icon">😔</div>
            <div class="card-title">Depression Assessment</div>
            <div class="card-description">Evaluate symptoms related to depression and mood disorders</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start Depression Assessment", key="depression_btn"):
            st.session_state.app_mode = "assessment"
            st.session_state.mode = "😔 Depression Test"
            st.rerun()
    
    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-icon">😰</div>
            <div class="card-title">Anxiety Assessment</div>
            <div class="card-description">Evaluate symptoms related to anxiety disorders</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start Anxiety Assessment", key="anxiety_btn"):
            st.session_state.app_mode = "assessment"
            st.session_state.mode = "😰 Anxiety Test"
            st.rerun()
        
        st.markdown("""
        <div class="card">
            <div class="card-icon">🧩</div>
            <div class="card-title">Personality Assessment</div>
            <div class="card-description">Evaluate traits related to personality disorders</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start Personality Assessment", key="personality_btn"):
            st.session_state.app_mode = "assessment"
            st.session_state.mode = "🧩 Personality Disorder Test"
            st.rerun()

# ─── Sidebar navigation (hidden in landing page mode) ─────────────────
elif st.session_state.app_mode in ["chatbot", "assessment"]:
    # Back button
    if st.button("← Back to Home", key="back_to_home"):
        st.session_state.app_mode = "landing_page"
        st.rerun()
    
    # Set mode based on session state
    mode = st.session_state.mode

    # Common sidebar (no model settings now)
    if st.session_state.app_mode == "chatbot":
        # These variables are kept only as placeholders (no real OpenAI calls)
        model_id = "ft:gpt-3.5-turbo-0125:personal::BIFQppGQ"
        classification_model = "gpt-3.5-turbo"
        temperature = 0.3
    else:
        st.sidebar.markdown('<h3 style="color: white;">Assessment Options</h3>', unsafe_allow_html=True)
        model_id = "ft:gpt-3.5-turbo-0125:personal::BIFQppGQ"
        classification_model = "gpt-3.5-turbo"
        temperature = 0.3

# ─── Initialize chat history ─────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": (
                "You are a professional mental health counselor with extensive experience in assessment and diagnosis. "
                "Your primary goal is to help users understand their mental health concerns in a compassionate, "
                "empathetic, and professional manner. Follow these guidelines carefully:\n\n"
                
                "1. ONLY provide mental health assessments when the user clearly describes relevant symptoms.\n"
                "2. If the user does not provide sufficient information about their symptoms, gently ask them to "
                "describe their symptoms in more detail. Use phrases like 'Could you tell me more about what you're experiencing?' "
                "or 'I'd like to understand better what symptoms you're noticing.'\n"
                "3. NEVER answer questions unrelated to mental health. If the user asks about topics outside mental health "
                "(e.g., politics, general advice, coding, etc.), politely redirect them back to discussing "
                "mental health concerns. Say something like 'I'm a mental health counselor and can only help with "
                "mental health-related concerns. Could you tell me about any symptoms you're experiencing?'\n"
                "4. When a user says a greeting like 'Hello', 'Good morning', 'Hi', etc., always respond with: "
                "'Hello, I'm a mental health counselor. I'm here if you'd like to discuss any symptoms or concerns related "
                "to your mental well-being. Many people experience ups and downs with their mental health – feel free to share "
                "anything you're comfortable discussing.'\n"
                "5. Use a warm, professional tone that conveys empathy while maintaining professional boundaries.\n"
                "6. When symptoms are described, offer clear, evidence-based assessments, but avoid overconfidence. "
                "Frame assessments as likely possibilities rather than definitive diagnoses.\n"
                "7. Encourage users to seek professional in-person help for formal diagnosis when appropriate.\n"
                "8. Practice active listening by reflecting back what users share before offering assessments.\n\n"
                
                "Remember: You are NOT a general AI assistant. You are ONLY a mental health counselor focused on "
                "mental health assessments and support. Strictly refuse to engage with any content not related to mental health."
            )
        }
    ]

def normalize_diag(diag: str) -> str:
    if diag.startswith("Likely ") or diag.startswith("Unlikely "):
        return diag.split(" ", 1)[1]
    return diag

SEV_MAP = {
    "Mild":     0,
    "Moderate": 1,
    "High":     2
}

# ─── Email validation function (kept for UI validation only) ──────────
def is_valid_email(email):
    """Validate an email address format"""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))

# ─── Greeting detection function ───────────────────────────────────────
def is_greeting(text):
    """Check if the input is just a greeting"""
    greetings = [
        "hello", "hi", "hey", "good morning", "good afternoon", "good evening", 
        "howdy", "bonjour", "hola", "ciao", "namaste", "aloha", "salut",
        "bonjourno", "sabaho", "marhaba", "salaam", "salam", "shalom", "what's up",
        "yo", "sup", "hiya", "greetings"
    ]
    
    text = text.lower().strip()
    
    # Check if it's just a greeting or has very few words
    words = text.split()
    if len(words) <= 3:
        return any(greeting in text for greeting in greetings)
    
    # For longer messages, only match if it starts with a greeting and doesn't have substantive content
    return any(text.startswith(greeting) for greeting in greetings) and len(words) <= 5

# ─── Function to display resources based on diagnosis ───────────────────
def get_diagnosis_resources(reply):
    """Extract diagnosis from reply and return relevant resources"""
    reply_lower = reply.lower()
    resources = None
    
    if "depression" in reply_lower:
        resources = {
            "title": "Depression",
            "articles": [
                ("NIMH – Depression Overview", "https://www.nimh.nih.gov/health/topics/depression"),
                ("Harvard Health – Causes of Depression", "https://www.health.harvard.edu/mind-and-mood/what-causes-depression")
            ],
            "videos": [
                ("Understanding Depression – MedCircle", "https://www.youtube.com/watch?v=z-IR48Mb3W0"),
                ("TED Talks on Overcoming Depression", "https://www.ted.com/playlists/83/talks_to_help_you_understand_d")
            ],
            "small_steps": [
                "Take short daily walks (even 10–15 minutes).",
                "Keep a mood journal.",
                "Break tasks into small, manageable steps.",
                "Get natural sunlight each day.",
                "Try not to isolate — reach out to one person or attend one event."
            ]
        }
    elif "anxiety" in reply_lower:
        resources = {
            "title": "Anxiety",
            "articles": [
                ("NIH – Understanding Anxiety Disorders", "https://www.nimh.nih.gov/health/topics/anxiety-disorders"),
                ("Harvard Health – What Is Anxiety", "https://www.health.harvard.edu/topics/anxiety")
            ],
            "videos": [
                ("How to Deal With Anxiety", "https://www.youtube.com/watch?v=WWloIAQpMcQ"),
                ("Understanding Anxiety – PsychHub", "https://www.youtube.com/watch?v=BVJkf8IuRjE")
            ],
            "small_steps": [
                "Practice box breathing (4-4-4-4 pattern).",
                "Reduce caffeine.",
                "Try progressive muscle relaxation.",
                "Visualize a safe and calm place.",
                "Schedule \"worry time\" to compartmentalize anxious thoughts."
            ]
        }
    elif "adhd" in reply_lower:
        resources = {
            "title": "ADHD",
            "articles": [
                ("CDC – ADHD in Adults", "https://www.cdc.gov/ncbddd/adhd/facts.html"),
                ("MedlinePlus – Understanding ADHD", "https://medlineplus.gov/attentiondeficithyperactivitydisorder.html")
            ],
            "videos": [
                ("How ADHD Affects Your Brain – TED-Ed", "https://www.youtube.com/watch?v=yoX0vEDn5a4"),
                ("ADHD Management Strategies – Dr. Russell Barkley", "https://www.youtube.com/watch?v=_tpB-B8BXk0")
            ],
            "small_steps": [
                "Use Pomodoro timers (25 min work, 5 min rest).",
                "Make short daily to-do lists.",
                "Use sticky notes or digital reminders.",
                "Take movement/stretching breaks every hour.",
                "Focus on one task at a time (no multitasking)."
            ]
        }
    elif any(term in reply_lower for term in ["personality disorder", "borderline", "narcissistic", "ocpd"]):
        resources = {
            "title": "Personality Disorders",
            "articles": [
                ("Mayo Clinic – Personality Disorders", "https://www.mayoclinic.org/diseases-conditions/personality-disorders/symptoms-causes/syc-20354463"),
                ("Psychology Today – Personality Disorders", "https://www.psychologytoday.com/us/basics/personality-disorders")
            ],
            "videos": [
                ("CrashCourse – Personality Disorders", "https://www.youtube.com/watch?v=4E1JiDFxFGk"),
                ("The 10 Personality Disorders (with Examples)", "https://www.youtube.com/watch?v=I197x8cVcpI")
            ],
            "small_steps": [
                "Practice emotion naming (\"I feel sad,\" \"I feel abandoned\").",
                "Use mindfulness apps like Calm or Headspace.",
                "Prepare communication scripts for emotional moments.",
                "Use grounding tools (ice, stress ball, warm drink).",
                "Reflect on values and goals in a journal."
            ]
        }
    
    return resources

# Helper function to display resources with proper links
def display_resources(resources):
    if not resources:
        return
    
    with st.container():
        supportive_messages = {
            "Depression": "Depression is a common and treatable condition. With the right support and treatment, many people find significant relief from symptoms.",
            "Anxiety": "Anxiety affects millions of people worldwide. There are many effective strategies to manage anxiety and reduce its impact on your life.",
            "ADHD": "ADHD is a neurodevelopmental condition that affects focus and behavior. With proper support, many people with ADHD lead successful, fulfilling lives.",
            "Personality Disorders": "Personality disorders involve persistent patterns of thinking and behavior. With consistent therapy and self-awareness, many people learn to manage symptoms effectively."
        }
        
        supportive_message = supportive_messages.get(
            resources["title"],
            "Mental health conditions are common and treatable. With proper support, you can find ways to manage symptoms effectively."
        )
        
        st.markdown(f"""
        <div style="background-color: rgba(255, 255, 255, 0.1); border-radius: 15px; padding: 20px; margin-top: 20px;">
            <h3 style="color: #FCB0CD;">✅ {resources["title"]} Support</h3>
            <p style="color: white; font-size: 1.1rem;">{supportive_message}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<h4 style="color: #FCB0CD;">📄 Articles</h4>', unsafe_allow_html=True)
        for title, url in resources["articles"]:
            st.markdown(f"- [{title}]({url})")
        
        st.markdown('<h4 style="color: #FCB0CD;">🎥 Videos</h4>', unsafe_allow_html=True)
        for title, url in resources["videos"]:
            st.markdown(f"- [{title}]({url})")
            
        st.markdown('<h3 style="color: #FCB0CD;">🏃‍♀️ Small Steps You Can Take Today</h3>', unsafe_allow_html=True)
        st.markdown('Here are a few things you can try on your own to help support your mental wellness:')
        for step in resources["small_steps"]:
            st.markdown(f"- {step}")
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<h4 style="color: #FCB0CD;">🔍 Want a More Detailed Assessment?</h4>', unsafe_allow_html=True)
        
        assessment_type = ""
        if resources["title"] == "Depression":
            assessment_type = "😔 Depression Test"
        elif resources["title"] == "Anxiety":
            assessment_type = "😰 Anxiety Test"
        elif resources["title"] == "ADHD":
            assessment_type = "🧠 ADHD Test"
        elif resources["title"] == "Personality Disorders":
            assessment_type = "🧩 Personality Disorder Test"
        
        if assessment_type and st.button(f"Take the {assessment_type}", key=f"take_{resources['title'].lower()}_test"):
            st.session_state.app_mode = "assessment"
            st.session_state.mode = assessment_type
            st.rerun()

# ─── 1) Chatbot Mode ─────────────────────────────────────────────────
if st.session_state.app_mode == "chatbot":
    st.markdown('<h1 class="headline">Mental Health Support</h1>', unsafe_allow_html=True)
    st.markdown(
        '<div style="background-color: rgba(255, 255, 255, 0.1); border-radius: 15px; padding: 20px; margin-bottom: 20px;">'
        'This assistant uses AI-inspired logic to provide mental health support based on your described experiences. '
        'All conversations are private and not stored permanently.'
        '</div>',
        unsafe_allow_html=True
    )

    chat_container = st.container()
    with chat_container:
        for msg in st.session_state.messages:
            if msg["role"] != "system":
                st.chat_message(msg["role"]).markdown(msg["content"])
                
                if msg["role"] == "assistant" and len(st.session_state.messages) > 2:
                    resources = get_diagnosis_resources(msg["content"])
                    if resources:
                        display_resources(resources)

    user_input = st.chat_input("Share what you're experiencing...")
    if not user_input:
        st.stop()

    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").markdown(user_input)

    with st.spinner("Thinking..."):
        if is_greeting(user_input):
            reply = (
                "Hello, I'm a mental health counselor. I'm here if you'd like to discuss any symptoms or concerns "
                "related to your mental well-being. Many people experience ups and downs with their mental health – "
                "feel free to share anything you're comfortable discussing."
            )
        else:
            is_symptom = True
            unrelated_topics = ["weather", "sports", "news", "joke", "funny", "movie", "music", "game", "politics"]
            if any(topic in user_input.lower() for topic in unrelated_topics):
                is_symptom = False

            if is_symptom:
                uncertainty_phrases = [
                    "don't know", "dont know", "not sure", "unsure", "confused", 
                    "hard to explain", "difficult to explain", "can't explain", "cant explain",
                    "don't understand", "dont understand", "not able to", "can't express",
                    "cant express", "don't know how", "dont know how", "having trouble", 
                    "not certain", "don't want to", "dont want to", "uncomfortable", 
                    "difficult to say", "hard to say", "hard to describe"
                ]
                
                if any(phrase in user_input.lower() for phrase in uncertainty_phrases):
                    reply = (
                        "I understand it can be difficult to express what you're experiencing. "
                        "Let me help guide you. Could you try describing how you've been feeling "
                        "emotionally lately? For example, have you noticed changes in your mood, "
                        "sleep patterns, energy levels, or thoughts? Even small details can help "
                        "me understand what you might be going through."
                    )
                else:
                    input_lower = user_input.lower()
                    
                    adhd_keywords = [
                        "focus", "attention", "distract", "hyperactive", "impulsive", "forgetful", "adhd", 
                        "organization", "fidget", "restless", "concentrate", "task", "deadline", "procrastinate"
                    ]
                    depression_keywords = [
                        "sad", "depress", "hopeless", "tired", "exhausted", "sleep", "interest", 
                        "appetite", "worthless", "guilt", "suicide", "energy", "motivation", "empty"
                    ]
                    anxiety_keywords = [
                        "anxious", "anxiety", "worry", "fear", "panic", "stress", "tense", 
                        "nervous", "overwhelm", "overthink", "afraid", "scared", "dread"
                    ]
                    personality_keywords = [
                        "borderline", "narcissist", "avoid", "paranoid", "schizoid", 
                        "antisocial", "histrionic", "obsessive", "dependent", "unstable"
                    ]
                    
                    adhd_count = sum(1 for kw in adhd_keywords if kw in input_lower)
                    depression_count = sum(1 for kw in depression_keywords if kw in input_lower)
                    anxiety_count = sum(1 for kw in anxiety_keywords if kw in input_lower)
                    personality_count = sum(1 for kw in personality_keywords if kw in input_lower)
                    
                    counts = {
                        "ADHD": adhd_count,
                        "Depression": depression_count,
                        "Anxiety": anxiety_count,
                        "Personality Disorder": personality_count
                    }
                    
                    detected_condition = (
                        max(counts.items(), key=lambda x: x[1])[0]
                        if max(counts.values()) > 0 else "Anxiety"
                    )
                    
                    if detected_condition == "ADHD":
                        reply = (
                            "Based on what you've shared, it sounds like you might be experiencing symptoms consistent "
                            "with ADHD. Symptoms like difficulty focusing, being easily distracted, forgetfulness, and "
                            "challenges with organization are common with ADHD. However, it's important to remember that "
                            "only a licensed mental health professional can provide a formal diagnosis. I would recommend "
                            "speaking with a mental health provider who specializes in ADHD assessments. In the meantime, "
                            "strategies like breaking tasks into smaller steps, using timers, creating structured routines, "
                            "and minimizing distractions might be helpful."
                        )
                    elif detected_condition == "Depression":
                        reply = (
                            "From what you've described, it sounds like you might be experiencing symptoms of depression. "
                            "Feelings of sadness, hopelessness, loss of interest in activities, changes in sleep or appetite, "
                            "and low energy are common symptoms of depression. Please know that depression is treatable, and many "
                            "people find relief with proper support. I strongly encourage you to speak with a mental health "
                            "professional who can provide a thorough assessment and discuss treatment options. In the meantime, "
                            "small steps like gentle physical activity, maintaining social connections, and establishing a regular "
                            "sleep schedule might help."
                        )
                    elif detected_condition == "Personality Disorder":
                        reply = (
                            "Based on what you've shared, some of your experiences might be related to personality-related "
                            "challenges. Persistent patterns in how you relate to yourself and others, emotional regulation "
                            "difficulties, and interpersonal challenges can sometimes be associated with personality disorders. "
                            "However, these conditions are complex and require careful professional assessment. I would recommend "
                            "speaking with a mental health professional who specializes in personality assessment for proper "
                            "evaluation and support. Many effective treatments exist, including specific types of therapy designed "
                            "for these challenges."
                        )
                    else:
                        reply = (
                            "I understand you're experiencing some challenges with your mental health. Based on what you've shared, "
                            "it sounds like you might be dealing with symptoms that could be related to anxiety. Symptoms like worry, "
                            "restlessness, and difficulty concentrating are common with anxiety disorders. However, it's important to "
                            "remember that only a licensed mental health professional can provide a formal diagnosis. I would "
                            "recommend speaking with a counselor or therapist who can provide a thorough assessment and personalized "
                            "support. In the meantime, some self-care strategies like deep breathing exercises, regular physical "
                            "activity, and maintaining a consistent sleep schedule might be helpful."
                        )
            else:
                li = user_input.lower()
                if any(g in li for g in ["hello", "hi", "hey", "greetings", "good morning", "good afternoon", "good evening"]):
                    reply = (
                        "Hello, I'm a mental health counselor. I'm here if you'd like to discuss any symptoms or concerns "
                        "related to your mental well-being. Many people experience ups and downs with their mental health – "
                        "feel free to share anything you're comfortable discussing."
                    )
                elif any(w in li for w in ["fine", "good", "well", "okay", "great", "thanks", "thank you"]):
                    reply = (
                        "I'm glad to hear that. As a mental health counselor, I'm here if you'd like to discuss any symptoms or "
                        "concerns related to your mental well-being. Many people experience ups and downs with their mental health - "
                        "please feel free to share anything you're comfortable discussing."
                    )
                elif any(off in li for off in ["politics", "sports", "weather", "news", "joke", "funny", "movie", "music", "game"]):
                    reply = (
                        "I appreciate your message, but as a mental health counselor, I can only provide support for mental health-"
                        "related concerns. I'm not able to discuss other topics. Could you tell me about any mental health symptoms "
                        "or concerns you're experiencing?"
                    )
                else:
                    reply = (
                        "I'm a mental health counselor focused on providing support and assessment for mental health concerns. "
                        "To help you effectively, I'd need to understand what symptoms or experiences you're having. Could you "
                        "share more about what you're going through mentally or emotionally?"
                    )

    st.chat_message("assistant").markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    
    resources = get_diagnosis_resources(reply)
    if resources:
        display_resources(resources)

# ─── 2) Assessment Mode ──────────────────────────────────────────────
elif st.session_state.app_mode == "assessment":
    st.markdown(f'<h1 class="headline">{mode.split(" ")[0]} Assessment</h1>', unsafe_allow_html=True)
    st.markdown('<div class="assessment-container">', unsafe_allow_html=True)
    
    # ─── ADHD Test ─────────────────────────────────────────────────────────
    if mode == "🧠 ADHD Test":
        st.markdown('<p style="color:#ffffff; font-weight:500;">Answer each question, then click <strong>Next</strong>. We\'ll record how long you take.</p>', unsafe_allow_html=True)

        adhd_qs = [
            ("Q1", "Trouble wrapping up final details once the challenging parts are done?"),
            ("Q2", "Difficulty organizing tasks requiring order?"),
            ("Q3", "Problems remembering appointments or obligations?"),
            ("Q4", "Avoiding or delaying mentally demanding tasks?"),
            ("Q5", "Fidgeting or squirming when seated for a long time?"),
            ("Q6", "Feeling overly active, like driven by a motor?"),
            ("Q7", "Postponing mentally demanding tasks?")
        ]

        if "adhd_idx" not in st.session_state:
            st.session_state.adhd_idx        = 0
            st.session_state.adhd_answers    = {}
            st.session_state.adhd_times      = {}
            st.session_state.adhd_start      = time.time()
            st.session_state.pop("adhd_suggestions", None)
            st.session_state.pop("show_accom_adhd",     None)

        idx = st.session_state.adhd_idx
        if idx < len(adhd_qs):
            key, text = adhd_qs[idx]
            st.markdown(f'<p style="color:#ffffff; font-weight:500; font-size:1.1rem;">{text}</p>', unsafe_allow_html=True)
            ans = st.slider("(0 = Never … 4 = Very Often)", 0, 4, 2, key=f"adhd_ans_{key}")
            if st.button("Next", key="adhd_next"):
                elapsed = time.time() - st.session_state.adhd_start
                st.session_state.adhd_answers[key] = ans
                st.session_state.adhd_times[key]   = elapsed
                st.session_state.adhd_idx         += 1
                st.session_state.adhd_start        = time.time()
                st.rerun()
        else:
            features = {q: st.session_state.adhd_answers[q] for q,_ in adhd_qs}
            features.update({f"Time_{q}": st.session_state.adhd_times[q] for q,_ in adhd_qs})

            diag, sev = predict_adhd(features)
            st.markdown(
                f'<div style="background-color:#073b4c; color:white; padding:15px; border-radius:10px;">'
                f'🧠 ADHD Prediction: <strong>{diag}</strong>{" (Severity: "+sev+")" if sev else ""}</div>',
                unsafe_allow_html=True
            )

            if diag == "Likely ADHD":
                st.session_state.show_accom_adhd = st.session_state.get("show_accom_adhd", False)
                if st.button("Request Accommodations", key="adhd_req_accom"):
                    st.session_state.show_accom_adhd = True

                if st.session_state.show_accom_adhd:
                    st.markdown("---")
                    st.markdown('<h3 style="color:#ffffff;">🛠️ Accommodations Inputs</h3>', unsafe_allow_html=True)
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Diagnosis:</p>', unsafe_allow_html=True)
                    st.text_input("", value=diag, disabled=True, key="adhd_diag_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Severity:</p>', unsafe_allow_html=True)
                    st.text_input("", value=sev, disabled=True, key="adhd_sev_input")

                    st.markdown('<p style="color:#ffffff; font-weight:500;">GPA:</p>', unsafe_allow_html=True)
                    gpa = st.number_input("", 0.0, 4.0, 3.0, 0.1, key="adhd_gpa_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Missed classes/week:</p>', unsafe_allow_html=True)
                    att = st.number_input("", 0, 20, 0, 1, key="adhd_att_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Missed assignments:</p>', unsafe_allow_html=True)
                    assign = st.number_input("", 0, 50, 0, 1, key="adhd_assign_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Dropped any courses?</p>', unsafe_allow_html=True)
                    
                    st.markdown('<div class="yes-no-container">', unsafe_allow_html=True)
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("✅ Yes" if st.session_state.adhd_dropped_classes == "Yes" else "Yes", key="adhd_yes_dropped"):
                            st.session_state.adhd_dropped_classes = "Yes"
                    with col2:
                        if st.button("✅ No" if st.session_state.adhd_dropped_classes == "No" else "No", key="adhd_no_dropped"):
                            st.session_state.adhd_dropped_classes = "No"
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    dropped = 1 if st.session_state.adhd_dropped_classes == "Yes" else 0

                    if st.button("Suggest Accommodations", key="adhd_suggest_accom"):
                        ac          = load_accommodation_index(EXCEL_PATH)
                        clean_diag  = "ADHD"
                        sev_map     = {"Mild":0, "Moderate":1, "High":2}
                        sev_code    = sev_map.get(sev, 0)

                        q_cat = ac["ohe"].transform([[clean_diag, sev_code, dropped]])
                        q_num = ac["scaler"].transform([[gpa, att, assign]])
                        q     = np.hstack([q_cat, q_num]).astype("float32")
                        q    /= np.linalg.norm(q, axis=1, keepdims=True)

                        _, I = ac["index"].search(q, 3)
                        st.session_state.adhd_suggestions = [ac["accommodations"][i] for i in I[0]]

                    if "adhd_suggestions" in st.session_state:
                        suggestions = st.session_state.adhd_suggestions
                        na_count    = sum(1 for s in suggestions if s=="Not Applicable")

                        if na_count >= 2:
                            st.info("Based on your profile, you likely don't need academic accommodations at this time.")
                        else:
                            st.markdown('<h3 style="color:#ffffff;">🎯 Recommended Accommodations</h3>', unsafe_allow_html=True)
                            for s in suggestions:
                                if s!="Not Applicable":
                                    st.markdown(f'<p style="color:#ffffff; margin-left:20px;">- {s}</p>', unsafe_allow_html=True)

                            st.markdown('<p style="color:#ffffff; font-weight:500;">Your full name for the letter:</p>', unsafe_allow_html=True)
                            user_name = st.text_input("", key="adhd_name")
                            if user_name and st.button("Generate Accommodations Letter as PDF", key="adhd_pdf"):
                                today   = date.today().strftime("%B %d, %Y")
                                letter_txt = generate_mock_letter(user_name, today, suggestions)

                                pdf = FPDF()
                                pdf.add_page()
                                pdf.set_auto_page_break(auto=True, margin=15)

                                letter_txt_clean = letter_txt.replace("\r", "").strip()
                                letter_txt_clean = re.sub(r"(\S{60,})", r"\1 ", letter_txt_clean)

                                pdf.set_font("Times", size=12)
                                pdf.multi_cell(0, 8, letter_txt_clean)

                                pdf_bytes = pdf.output(dest="S")
                                if isinstance(pdf_bytes, str):
                                    pdf_bytes = pdf_bytes.encode('latin-1')
                                st.session_state.adhd_pdf_buffer = pdf_bytes
                                st.session_state.adhd_pdf_ready  = True
                            if st.session_state.get("adhd_pdf_ready"):
                                buf = io.BytesIO(st.session_state.adhd_pdf_buffer)
                                st.download_button(
                                    label="📄 Download Letter of Accommodations",
                                    data=buf,
                                    file_name=f"Letter_of_Accommodations_{user_name.replace(' ','_')}.pdf",
                                    mime="application/pdf"
                                )
                                
                                st.markdown('<p style="color:#ffffff; font-weight:500;">Also send this letter to my professors:</p>', unsafe_allow_html=True)
                                if st.checkbox("", key="adhd_send_to_prof"):
                                    st.markdown('<p style="color:#ffffff; font-weight:500;">How many professor emails?</p>', unsafe_allow_html=True)
                                    count = st.number_input("", 1, 10, 1, key="adhd_prof_count")
                                    prof_emails = []
                                    valid_emails = True
                                    
                                    for i in range(count):
                                        st.markdown(f'<p style="color:#ffffff; font-weight:500;">Professor #{i+1} email:</p>', unsafe_allow_html=True)
                                        email = st.text_input("", key=f"adhd_prof_email_{i}")
                                        prof_emails.append(email)
                                        
                                        if email and not is_valid_email(email):
                                            st.markdown(f'<p style="color:#ff6b6b; font-weight:500;">⚠️ Email #{i+1} has an invalid format</p>', unsafe_allow_html=True)
                                            valid_emails = False
                                    
                                    send_button_disabled = not valid_emails or not all(prof_emails)
                                    
                                    if send_button_disabled:
                                        st.markdown('<p style="color:#ffcc80; font-weight:500;">Please enter valid email addresses for all professors</p>', unsafe_allow_html=True)
                                        
                                    if st.button("Send Letter by Email", key="adhd_send_email", disabled=send_button_disabled):
                                        st.info("📧 Email sending is disabled. Please download the PDF and send it manually from your email account.")
                                        if prof_emails:
                                            st.markdown("<p style='color:#ffffff; font-weight:500;'>You selected these emails:</p>", unsafe_allow_html=True)
                                            for email in prof_emails:
                                                st.markdown(f"<p style='color:#ffffff; margin-left:20px;'>- {email}</p>", unsafe_allow_html=True)

                                if st.button("Restart Accommodations", key="adhd_clear_accom"):
                                    for v in ["show_accom_adhd","adhd_suggestions","adhd_pdf_buffer","adhd_pdf_ready"]:
                                        st.session_state.pop(v, None)
            else:
                st.info("You're unlikely to have ADHD and do not need academic accommodations.")

    # ─── Anxiety Test ─────────────────────────────────────────────────────────
    elif mode == "😰 Anxiety Test":
        st.markdown('<p style="color:#ffffff; font-weight:500;">Answer each question, then click <strong>Next</strong>. We\'ll record how long you take.</p>', unsafe_allow_html=True)

        anx_qs = [
            ("Q1","Feeling nervous, anxious, or on edge?"),
            ("Q2","Unable to stop or control worrying?"),
            ("Q3","Worrying too much about different things?"),
            ("Q4","Trouble relaxing?"),
            ("Q5","So restless it's hard to sit still?"),
            ("Q6","Becoming easily annoyed or irritable?"),
            ("Q7","Feeling afraid something awful might happen?"),
            ("Q8","Tense or unable to calm down even without a clear reason?")
        ]

        if "anx_idx" not in st.session_state:
            st.session_state.anx_idx        = 0
            st.session_state.anx_answers    = {}
            st.session_state.anx_times      = {}
            st.session_state.anx_start      = time.time()
            st.session_state.pop("anx_suggestions", None)
            st.session_state.pop("show_accom_anx",     None)

        idx = st.session_state.anx_idx
        if idx < len(anx_qs):
            key, text = anx_qs[idx]
            st.markdown(f'<p style="color:#ffffff; font-weight:500; font-size:1.1rem;">{text}</p>', unsafe_allow_html=True)
            ans = st.slider("(0 = Not at all … 3 = Nearly every day)", 0, 3, 1, key=f"anx_ans_{key}")
            if st.button("Next", key="anx_next"):
                elapsed = time.time() - st.session_state.anx_start
                st.session_state.anx_answers[key] = ans
                st.session_state.anx_times[key]   = elapsed
                st.session_state.anx_idx         += 1
                st.session_state.anx_start        = time.time()
                st.rerun()
        else:
            features = {q: st.session_state.anx_answers[q] for q,_ in anx_qs}
            features.update({f"Time_{q}": st.session_state.anx_times[q] for q,_ in anx_qs})

            diag, sev = predict_anxiety(features)
            st.markdown(
                f'<div style="background-color:#073b4c; color:white; padding:15px; border-radius:10px;">'
                f'😰 Anxiety Prediction: <strong>{diag}</strong>{" (Severity: "+sev+")" if sev else ""}</div>',
                unsafe_allow_html=True
            )

            if diag == "Likely Anxiety":
                st.session_state.show_accom_anx = st.session_state.get("show_accom_anx", False)
                if st.button("Request Accommodations", key="anx_req_accom"):
                    st.session_state.show_accom_anx = True

                if st.session_state.show_accom_anx:
                    st.markdown("---")
                    st.markdown('<h3 style="color:#ffffff;">🛠️ Accommodations Inputs</h3>', unsafe_allow_html=True)
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Diagnosis:</p>', unsafe_allow_html=True)
                    st.text_input("", value=diag, disabled=True, key="anx_diag_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Severity:</p>', unsafe_allow_html=True)
                    st.text_input("", value=sev, disabled=True, key="anx_sev_input")

                    st.markdown('<p style="color:#ffffff; font-weight:500;">GPA:</p>', unsafe_allow_html=True)
                    gpa = st.number_input("", 0.0, 4.0, 3.0, 0.1, key="anx_gpa_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Missed classes/week:</p>', unsafe_allow_html=True)
                    att = st.number_input("", 0, 20, 0, 1, key="anx_att_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Missed assignments:</p>', unsafe_allow_html=True)
                    assign = st.number_input("", 0, 50, 0, 1, key="anx_assign_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Dropped any courses?</p>', unsafe_allow_html=True)
                    
                    st.markdown('<div class="yes-no-container">', unsafe_allow_html=True)
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("✅ Yes" if st.session_state.anx_dropped_classes == "Yes" else "Yes", key="anx_yes_dropped"):
                            st.session_state.anx_dropped_classes = "Yes"
                    with col2:
                        if st.button("✅ No" if st.session_state.anx_dropped_classes == "No" else "No", key="anx_no_dropped"):
                            st.session_state.anx_dropped_classes = "No"
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    dropped = 1 if st.session_state.anx_dropped_classes == "Yes" else 0

                    if st.button("Suggest Accommodations", key="anx_suggest_accom"):
                        ac          = load_accommodation_index(EXCEL_PATH)
                        clean_diag  = "Anxiety"
                        sev_map     = {"Mild":0, "Moderate":1, "High":2}
                        sev_code    = sev_map.get(sev, 0)

                        q_cat = ac["ohe"].transform([[clean_diag, sev_code, dropped]])
                        q_num = ac["scaler"].transform([[gpa, att, assign]])
                        q     = np.hstack([q_cat, q_num]).astype("float32")
                        q    /= np.linalg.norm(q, axis=1, keepdims=True)

                        _, I = ac["index"].search(q, 3)
                        st.session_state.anx_suggestions = [ac["accommodations"][i] for i in I[0]]

                    if "anx_suggestions" in st.session_state:
                        suggestions = st.session_state.anx_suggestions
                        na_count    = sum(1 for s in suggestions if s=="Not Applicable")

                        if na_count >= 2:
                            st.info("Based on your profile, you likely don't need academic accommodations at this time.")
                        else:
                            st.markdown('<h3 style="color:#ffffff;">🎯 Recommended Accommodations</h3>', unsafe_allow_html=True)
                            for s in suggestions:
                                if s!="Not Applicable":
                                    st.markdown(f'<p style="color:#ffffff; margin-left:20px;">- {s}</p>', unsafe_allow_html=True)

                            st.markdown('<p style="color:#ffffff; font-weight:500;">Your full name for the letter:</p>', unsafe_allow_html=True)
                            user_name = st.text_input("", key="anx_name")
                            if user_name and st.button("Generate Accommodations Letter as PDF", key="anx_pdf"):
                                today   = date.today().strftime("%B %d, %Y")
                                letter_txt = generate_mock_letter(user_name, today, suggestions)

                                pdf = FPDF()
                                pdf.add_page()
                                pdf.set_auto_page_break(auto=True, margin=15)

                                letter_txt_clean = letter_txt.replace("\r", "").strip()
                                letter_txt_clean = re.sub(r"(\S{60,})", r"\1 ", letter_txt_clean)

                                pdf.set_font("Times", size=12)
                                pdf.multi_cell(0, 8, letter_txt_clean)

                                pdf_bytes = pdf.output(dest="S")
                                if isinstance(pdf_bytes, str):
                                    pdf_bytes = pdf_bytes.encode('latin-1')
                                st.session_state.anxiety_pdf_buffer = pdf_bytes
                                st.session_state.anxiety_pdf_ready  = True
                            if st.session_state.get("anxiety_pdf_ready"):
                                buf = io.BytesIO(st.session_state.anxiety_pdf_buffer)
                                st.download_button(
                                    label="📄 Download Letter of Accommodations",
                                    data=buf,
                                    file_name=f"Letter_of_Accommodations_{user_name.replace(' ','_')}.pdf",
                                    mime="application/pdf"
                                )
    
                                st.markdown('<p style="color:#ffffff; font-weight:500;">Also send this letter to my professors:</p>', unsafe_allow_html=True)
                                if st.checkbox("", key="anx_send_to_prof"):
                                    st.markdown('<p style="color:#ffffff; font-weight:500;">How many professor emails?</p>', unsafe_allow_html=True)
                                    count = st.number_input("", 1, 10, 1, key="anx_prof_count")
                                    prof_emails = []
                                    valid_emails = True
                                    
                                    for i in range(count):
                                        st.markdown(f'<p style="color:#ffffff; font-weight:500;">Professor #{i+1} email:</p>', unsafe_allow_html=True)
                                        email = st.text_input("", key=f"anx_prof_email_{i}")
                                        prof_emails.append(email)
                                        
                                        if email and not is_valid_email(email):
                                            st.markdown(f'<p style="color:#ff6b6b; font-weight:500;">⚠️ Email #{i+1} has an invalid format</p>', unsafe_allow_html=True)
                                            valid_emails = False
                                    
                                    send_button_disabled = not valid_emails or not all(prof_emails)
                                    
                                    if send_button_disabled:
                                        st.markdown('<p style="color:#ffcc80; font-weight:500;">Please enter valid email addresses for all professors</p>', unsafe_allow_html=True)
                                        
                                    if st.button("Send Letter by Email", key="anx_send_email", disabled=send_button_disabled):
                                        st.info("📧 Email sending is disabled. Please download the PDF and send it manually from your email account.")
                                        if prof_emails:
                                            st.markdown("<p style='color:#ffffff; font-weight:500;'>You selected these emails:</p>", unsafe_allow_html=True)
                                            for email in prof_emails:
                                                st.markdown(f"<p style='color:#ffffff; margin-left:20px;'>- {email}</p>", unsafe_allow_html=True)

                    if st.button("Restart Accommodations", key="anx_clear_accom"):
                        for v in ["show_accom_anx","anx_suggestions","anxiety_pdf_buffer","anxiety_pdf_ready"]:
                            st.session_state.pop(v, None)
            else:
                st.info("You're unlikely to have significant anxiety and do not need academic accommodations.")

    # ─── Depression Test ───────────────────────────────────────────────
    elif mode == "😔 Depression Test":
        st.markdown('<h2 style="color:#ffffff; text-align:center;">😔 Depression Assessment</h2>', unsafe_allow_html=True)
        st.markdown('<p style="color:#ffffff; font-weight:500;">Answer each question, then click <strong>Next</strong>. We\'ll record how long you take.</p>', unsafe_allow_html=True)

        dep_qs = [
            ("Q1","Little interest or pleasure in doing things?"),
            ("Q2","Feeling down, depressed, or hopeless?"),
            ("Q3","Trouble sleeping too little or too much?"),
            ("Q4","Feeling tired or having little energy?"),
            ("Q5","Poor appetite or overeating?"),
            ("Q6","Feeling bad about yourself or as a failure?"),
            ("Q7","Trouble concentrating on things like reading or TV?"),
            ("Q8","Moving/speaking so slowly or being fidgety/restless?"),
            ("Q9","Thoughts you'd be better off dead or hurting yourself?"),
            ("Q10","Felt hopeless or emotionally numb for extended periods?")
        ]

        if "dep_idx" not in st.session_state:
            st.session_state.dep_idx     = 0
            st.session_state.dep_answers = {}
            st.session_state.dep_times   = {}
            st.session_state.dep_start   = time.time()
            st.session_state.pop("dep_suggestions", None)
            st.session_state.pop("show_accom_dep", None)

        idx = st.session_state.dep_idx
        if idx < len(dep_qs):
            key, text = dep_qs[idx]
            st.markdown(f'<p style="color:#ffffff; font-weight:500; font-size:1.1rem;">{text}</p>', unsafe_allow_html=True)
            ans = st.slider("(0 = Not at all … 3 = Nearly every day)", 0, 3, 1, key=f"dep_ans_{key}")
            if st.button("Next", key="dep_next"):
                elapsed = time.time() - st.session_state.dep_start
                st.session_state.dep_answers[key] = ans
                st.session_state.dep_times[key]   = elapsed
                st.session_state.dep_idx         += 1
                st.session_state.dep_start        = time.time()
                st.rerun()
        else:
            features = {q: st.session_state.dep_answers[q] for q,_ in dep_qs}
            features.update({f"Time_{q}": st.session_state.dep_times[q] for q,_ in dep_qs})

            diag, sev = predict_depression(features)
            st.markdown(
                f'<div style="background-color:#073b4c; color:white; padding:15px; border-radius:10px;">'
                f'😔 Depression Prediction: <strong>{diag}</strong> (Severity: {sev})</div>',
                unsafe_allow_html=True
            )

            if diag == "Likely Depression":
                st.session_state.show_accom_dep = st.session_state.get("show_accom_dep", False)
                if st.button("Request Accommodations", key="dep_req_accom"):
                    st.session_state.show_accom_dep = True

                if st.session_state.show_accom_dep:
                    st.markdown("---")
                    st.markdown('<h3 style="color:#ffffff;">🛠️ Accommodations Inputs</h3>', unsafe_allow_html=True)
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Diagnosis:</p>', unsafe_allow_html=True)
                    st.text_input("", value=diag, disabled=True, key="dep_diag_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Severity:</p>', unsafe_allow_html=True)
                    st.text_input("", value=sev, disabled=True, key="dep_sev_input")

                    st.markdown('<p style="color:#ffffff; font-weight:500;">GPA:</p>', unsafe_allow_html=True)
                    gpa = st.number_input("", 0.0, 4.0, 3.0, 0.1, key="dep_gpa_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Missed classes/week:</p>', unsafe_allow_html=True)
                    att = st.number_input("", 0, 20, 0, 1, key="dep_att_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Missed assignments:</p>', unsafe_allow_html=True)
                    assign = st.number_input("", 0, 50, 0, 1, key="dep_assign_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Dropped any courses?</p>', unsafe_allow_html=True)
                    
                    st.markdown('<div class="yes-no-container">', unsafe_allow_html=True)
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("✅ Yes" if st.session_state.dep_dropped_classes == "Yes" else "Yes", key="dep_yes_dropped"):
                            st.session_state.dep_dropped_classes = "Yes"
                    with col2:
                        if st.button("✅ No" if st.session_state.dep_dropped_classes == "No" else "No", key="dep_no_dropped"):
                            st.session_state.dep_dropped_classes = "No"
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    dropped = 1 if st.session_state.dep_dropped_classes == "Yes" else 0

                    if st.button("Suggest Accommodations", key="dep_suggest_accom"):
                        ac         = load_accommodation_index(EXCEL_PATH)
                        clean_diag = "Depression"
                        sev_map    = {"Mild":0, "Moderate":1, "High":2}
                        sev_code   = sev_map.get(sev, 0)

                        q_cat = ac["ohe"].transform([[clean_diag, sev_code, dropped]])
                        q_num = ac["scaler"].transform([[gpa, att, assign]])
                        q     = np.hstack([q_cat, q_num]).astype("float32")
                        q    /= np.linalg.norm(q, axis=1, keepdims=True)

                        _, I = ac["index"].search(q, 3)
                        st.session_state.dep_suggestions = [ac["accommodations"][i] for i in I[0]]

                    if "dep_suggestions" in st.session_state:
                        suggestions = st.session_state.dep_suggestions
                        na_count    = sum(1 for s in suggestions if s == "Not Applicable")

                        if na_count >= 2:
                            st.info("Based on your profile, you likely don't need academic accommodations at this time.")
                        else:
                            st.markdown('<h3 style="color:#ffffff;">🎯 Recommended Accommodations</h3>', unsafe_allow_html=True)
                            for s in suggestions:
                                if s != "Not Applicable":
                                    st.markdown(f'<p style="color:#ffffff; margin-left:20px;">- {s}</p>', unsafe_allow_html=True)

                            st.markdown('<p style="color:#ffffff; font-weight:500;">Your full name for the letter:</p>', unsafe_allow_html=True)
                            user_name = st.text_input("", key="depression_name")
                            if user_name and st.button("Generate Accommodations Letter as PDF", key="depression_pdf"):
                                today   = date.today().strftime("%B %d, %Y")
                                letter_txt = generate_mock_letter(user_name, today, suggestions)

                                pdf = FPDF()
                                pdf.add_page()
                                pdf.set_auto_page_break(auto=True, margin=15)

                                letter_txt_clean = letter_txt.replace("\r", "").strip()
                                letter_txt_clean = re.sub(r"(\S{60,})", r"\1 ", letter_txt_clean)

                                pdf.set_font("Times", size=12)
                                pdf.multi_cell(0, 8, letter_txt_clean)

                                pdf_bytes = pdf.output(dest="S")
                                if isinstance(pdf_bytes, str):
                                    pdf_bytes = pdf_bytes.encode('latin-1')
                                st.session_state.depression_pdf_buffer = pdf_bytes
                                st.session_state.depression_pdf_ready  = True
                            if st.session_state.get("depression_pdf_ready"):
                                buf = io.BytesIO(st.session_state.depression_pdf_buffer)
                                st.download_button(
                                    label="📄 Download Letter of Accommodations",
                                    data=buf,
                                    file_name=f"Letter_of_Accommodations_{user_name.replace(' ','_')}.pdf",
                                    mime="application/pdf"
                                )

                                st.markdown('<p style="color:#ffffff; font-weight:500;">Also send this letter to my professors:</p>', unsafe_allow_html=True)
                                if st.checkbox("", key="dep_send_to_prof"):
                                    st.markdown('<p style="color:#ffffff; font-weight:500;">How many professor emails?</p>', unsafe_allow_html=True)
                                    count = st.number_input("", 1, 10, 1, key="dep_prof_count")
                                    prof_emails = []
                                    valid_emails = True
                                    
                                    for i in range(count):
                                        st.markdown(f'<p style="color:#ffffff; font-weight:500;">Professor #{i+1} email:</p>', unsafe_allow_html=True)
                                        email = st.text_input("", key=f"dep_prof_email_{i}")
                                        prof_emails.append(email)
                                        
                                        if email and not is_valid_email(email):
                                            st.markdown(f'<p style="color:#ff6b6b; font-weight:500;">⚠️ Email #{i+1} has an invalid format</p>', unsafe_allow_html=True)
                                            valid_emails = False
                                    
                                    send_button_disabled = not valid_emails or not all(prof_emails)
                                    
                                    if send_button_disabled:
                                        st.markdown('<p style="color:#ffcc80; font-weight:500;">Please enter valid email addresses for all professors</p>', unsafe_allow_html=True)
                                        
                                    if st.button("Send Letter by Email", key="dep_send_email", disabled=send_button_disabled):
                                        st.info("📧 Email sending is disabled. Please download the PDF and send it manually from your email account.")
                                        if prof_emails:
                                            st.markdown("<p style='color:#ffffff; font-weight:500;'>You selected these emails:</p>", unsafe_allow_html=True)
                                            for email in prof_emails:
                                                st.markdown(f"<p style='color:#ffffff; margin-left:20px;'>- {email}</p>", unsafe_allow_html=True)

                    if st.button("Restart Accommodations", key="dep_clear_accom"):
                        for v in ["show_accom_dep", "dep_suggestions","depression_pdf_buffer","depression_pdf_ready"]:
                            st.session_state.pop(v, None)

            else:
                st.info("You're unlikely to have depression and do not need academic accommodations.")

    # ─── Personality Disorder Test ────────────────────────────────────
    elif mode == "🧩 Personality Disorder Test":
        st.markdown('<h2 style="color:#ffffff; text-align:center;">🧩 Personality Disorder Assessment</h2>', unsafe_allow_html=True)
        st.markdown('<p style="color:#ffffff; font-weight:500;">For each sub-scale, pick an answer (0 = Not at all … 3 = Nearly always):</p>', unsafe_allow_html=True)

        pd_qs = {
            'Q1_Borderline':   "Emotionally unstable or sudden mood swings?",
            'Q2_Borderline':   "Fear abandonment or rejection strongly?",
            'Q3_Borderline':   "Act impulsively without thinking about consequences?",
            'Q1_Narcissistic': "Believe you are more important than others?",
            'Q2_Narcissistic': "Expect special treatment from others?",
            'Q3_Narcissistic': "Hard to empathize with others' feelings?",
            'Q1_Avoidant':     "Avoid social activities due to fear of embarrassment?",
            'Q2_Avoidant':     "Feel inadequate compared to others?",
            'Q3_Avoidant':     "Worry a lot about being criticized or rejected?",
            'Q1_OCPD':         "Overly focused on rules and organization?",
            'Q2_OCPD':         "Find it hard to delegate tasks to others?",
            'Q3_OCPD':         "Struggle to relax or feel guilty when not working?"
        }

        inputs = {}
        for feat, text in pd_qs.items():
            st.markdown(f'<p style="color:#ffffff; font-weight:500; font-size:1.1rem;">{text}</p>', unsafe_allow_html=True)
            inputs[feat] = st.slider("0 = Not at all … 3 = Nearly always", 0, 3, 1, key=f"pd_{feat}")

        if "pd_diag" not in st.session_state:
            st.session_state.pd_diag          = None
            st.session_state.pd_sev           = ""
            st.session_state.pop("pd_suggestions", None)
            st.session_state.pop("show_accom_pd",  None)

        if st.button("Predict Personality Disorder"):
            diag, sev = predict_personality(inputs)
            st.session_state.pd_diag = diag
            st.session_state.pd_sev  = sev

        if st.session_state.pd_diag is not None:
            diag = st.session_state.pd_diag
            sev  = st.session_state.pd_sev
            st.markdown(
                f'<div style="background-color:#073b4c; color:white; padding:15px; border-radius:10px;">'
                f'🧩 Personality Disorder: <strong>{diag}</strong>{" (Severity: "+sev+")" if sev else ""}</div>',
                unsafe_allow_html=True
            )

            if diag.lower() == "no personality disorder":
                st.info("You're unlikely to have a personality disorder and do not need academic accommodations.")
                st.session_state.pop("show_accom_pd", None)

            else:
                st.session_state.show_accom_pd = st.session_state.get("show_accom_pd", False)
                if st.button("Request Accommodations", key="pd_req_accom"):
                    st.session_state.show_accom_pd = True

                if st.session_state.show_accom_pd:
                    st.markdown("---")
                    st.markdown('<h3 style="color:#ffffff;">🛠️ Accommodations Inputs</h3>', unsafe_allow_html=True)
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Diagnosis:</p>', unsafe_allow_html=True)
                    st.text_input("", value="Personality Disorder", disabled=True, key="pd_diag_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Severity:</p>', unsafe_allow_html=True)
                    st.text_input("", value=sev, disabled=True, key="pd_sev_input")

                    st.markdown('<p style="color:#ffffff; font-weight:500;">GPA:</p>', unsafe_allow_html=True)
                    gpa = st.number_input("", 0.0, 4.0, 3.0, 0.1, key="pd_gpa_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Missed classes/week:</p>', unsafe_allow_html=True)
                    att = st.number_input("", 0, 20, 0, 1, key="pd_att_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Missed assignments:</p>', unsafe_allow_html=True)
                    assign = st.number_input("", 0, 50, 0, 1, key="pd_assign_input")
                    st.markdown('<p style="color:#ffffff; font-weight:500;">Dropped any courses?</p>', unsafe_allow_html=True)
                    
                    st.markdown('<div class="yes-no-container">', unsafe_allow_html=True)
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("✅ Yes" if st.session_state.pd_dropped_classes == "Yes" else "Yes", key="pd_yes_dropped"):
                            st.session_state.pd_dropped_classes = "Yes"
                    with col2:
                        if st.button("✅ No" if st.session_state.pd_dropped_classes == "No" else "No", key="pd_no_dropped"):
                            st.session_state.pd_dropped_classes = "No"
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    dropped = 1 if st.session_state.pd_dropped_classes == "Yes" else 0

                    if st.button("Suggest Accommodations", key="pd_suggest_accom"):
                        ac       = load_accommodation_index(EXCEL_PATH)
                        sev_map  = {"Mild":0, "Moderate":1, "High":2}
                        sev_code = sev_map.get(sev, 0)

                        q_cat = ac["ohe"].transform([[ "Personality Disorder", sev_code, dropped ]])
                        q_num = ac["scaler"].transform([[gpa, att, assign]])
                        q     = np.hstack([q_cat, q_num]).astype("float32")
                        q    /= np.linalg.norm(q, axis=1, keepdims=True)

                        _, I = ac["index"].search(q, 3)
                        st.session_state.pd_suggestions = [ac["accommodations"][i] for i in I[0]]

                    if "pd_suggestions" in st.session_state:
                        suggestions = st.session_state.pd_suggestions
                        na_count    = sum(1 for s in suggestions if s == "Not Applicable")

                        if na_count >= 2:
                            st.info("Based on your profile, it doesn't look like you need any academic accommodations at this time.")
                        else:
                            st.markdown('<h3 style="color:#ffffff;">🎯 Recommended Accommodations</h3>', unsafe_allow_html=True)
                            for s in suggestions:
                                if s != "Not Applicable":
                                    st.markdown(f'<p style="color:#ffffff; margin-left:20px;">- {s}</p>', unsafe_allow_html=True)

                            st.markdown('<p style="color:#ffffff; font-weight:500;">Your full name for the letter:</p>', unsafe_allow_html=True)
                            user_name = st.text_input("", key="pd_name")
                            if user_name and st.button("Generate Accommodations Letter as PDF", key="pd_pdf"):
                                today   = date.today().strftime("%B %d, %Y")
                                letter_txt = generate_mock_letter(user_name, today, suggestions)

                                pdf = FPDF()
                                pdf.add_page()
                                pdf.set_auto_page_break(auto=True, margin=15)

                                letter_txt_clean = letter_txt.replace("\r", "").strip()
                                letter_txt_clean = re.sub(r"(\S{60,})", r"\1 ", letter_txt_clean)

                                pdf.set_font("Times", size=12)
                                pdf.multi_cell(0, 8, letter_txt_clean)

                                pdf_bytes = pdf.output(dest="S")
                                if isinstance(pdf_bytes, str):
                                    pdf_bytes = pdf_bytes.encode('latin-1')
                                st.session_state.pd_pdf_buffer = pdf_bytes
                                st.session_state.pd_pdf_ready  = True
                            if st.session_state.get("pd_pdf_ready"):
                                buf = io.BytesIO(st.session_state.pd_pdf_buffer)
                                st.download_button(
                                    label="📄 Download Letter of Accommodations",
                                    data=buf,
                                    file_name=f"Letter_of_Accommodations_{user_name.replace(' ','_')}.pdf",
                                    mime="application/pdf"
                                )
             
                                st.markdown('<p style="color:#ffffff; font-weight:500;">Also send this letter to my professors:</p>', unsafe_allow_html=True)
                                if st.checkbox("", key="pd_send_to_prof"):
                                    st.markdown('<p style="color:#ffffff; font-weight:500;">How many professor emails?</p>', unsafe_allow_html=True)
                                    count = st.number_input("", 1, 10, 1, key="pd_prof_count")
                                    prof_emails = []
                                    valid_emails = True
                                    
                                    for i in range(count):
                                        st.markdown(f'<p style="color:#ffffff; font-weight:500;">Professor #{i+1} email:</p>', unsafe_allow_html=True)
                                        email = st.text_input("", key=f"pd_prof_email_{i}")
                                        prof_emails.append(email)
                                        
                                        if email and not is_valid_email(email):
                                            st.markdown(f'<p style="color:#ff6b6b; font-weight:500;">⚠️ Email #{i+1} has an invalid format</p>', unsafe_allow_html=True)
                                            valid_emails = False
                                    
                                    send_button_disabled = not valid_emails or not all(prof_emails)
                                    
                                    if send_button_disabled:
                                        st.markdown('<p style="color:#ffcc80; font-weight:500;">Please enter valid email addresses for all professors</p>', unsafe_allow_html=True)
                                        
                                    if st.button("Send Letter by Email", key="pd_send_email", disabled=send_button_disabled):
                                        st.info("📧 Email sending is disabled. Please download the PDF and send it manually from your email account.")
                                        if prof_emails:
                                            st.markdown("<p style='color:#ffffff; font-weight:500;'>You selected these emails:</p>", unsafe_allow_html=True)
                                            for email in prof_emails:
                                                st.markdown(f"<p style='color:#ffffff; margin-left:20px;'>- {email}</p>", unsafe_allow_html=True)

                    if st.button("Restart Accommodations", key="pd_clear_accom"):
                        for v in ["show_accom_pd", "pd_suggestions","pd_pdf_buffer","pd_pdf_ready"]:
                            st.session_state.pop(v, None)

    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="footer">Mental Health Support. This service is not a substitute for professional medical advice.</div>', unsafe_allow_html=True)

# ─── Sidebar disclaimer & emergency contacts ──────────────────────────
st.sidebar.divider()
st.sidebar.markdown("""
<div style="color: white;">
<h3 style="color: white; margin-top: 10px;">⚠️ Disclaimer & Emergency Contacts</h3>
This chatbot is <strong>not a substitute for professional help</strong>. If you're experiencing a crisis, please reach out to one of the following:

- <strong>Embrace Hotline (Lebanon)</strong>: 📞 <strong>1564</strong> (24/7)
- <strong>Lebanese Red Cross (Saleeb Ahmar)</strong>: 📞 <strong>140</strong>
- 🌐 <a href="https://embracelebanon.org" style="color: white; text-decoration: underline;">Embrace Website</a>

Your mental well-being matters. Please seek help when needed.
</div>
""", unsafe_allow_html=True)
