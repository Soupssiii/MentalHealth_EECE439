import joblib
import numpy as np
from pytorch_tabnet.tab_model import TabNetClassifier

# 1. Feature lists
FEATURES = {
    "ADHD": [
        'Q1','Q2','Q3','Q4','Q5','Q6','Q7',
        'Time_Q1','Time_Q2','Time_Q3','Time_Q4','Time_Q5','Time_Q6','Time_Q7'
    ],
    "Anxiety": [
        'Q1','Q2','Q3','Q4','Q5','Q6','Q7','Q8',
        'Time_Q1','Time_Q2','Time_Q3','Time_Q4',
        'Time_Q5','Time_Q6','Time_Q7','Time_Q8'
    ],
    "Depression": [
        'Q1','Q2','Q3','Q4','Q5','Q6','Q7','Q8','Q9','Q10',
        'Time_Q1','Time_Q2','Time_Q3','Time_Q4','Time_Q5',
        'Time_Q6','Time_Q7','Time_Q8','Time_Q9','Time_Q10'
    ],
    "Personality Disorder": [
        'Q1_Borderline','Q2_Borderline','Q3_Borderline',
        'Q1_Narcissistic','Q2_Narcissistic','Q3_Narcissistic',
        'Q1_Avoidant','Q2_Avoidant','Q3_Avoidant',
        'Q1_OCPD','Q2_OCPD','Q3_OCPD'
    ]
}

# 2. Thresholds for the binary models
THRESHOLDS = {
    "ADHD":       0.50,
    "Anxiety":    0.50,
    "Depression": 0.45
}

PD_LABELS = {
    0: "Severe Personality Disorder",
    1: "Borderline",
    2: "OCPD",
    3: "Narcissistic",
    4: "No Personality Disorder"
}

# 3. Load scalers
SCALERS = {
    "ADHD":       joblib.load("scaler_adhd.pkl"),
    "Anxiety":    joblib.load("scaler_anxiety.pkl"),
    "Depression": joblib.load("scaler_depression.pkl"),
    "Personality Disorder": joblib.load("scaler_personality.pkl")
}

# 4. Load the Personality Disorder label encoder
LE_PERSONALITY = joblib.load("le_personality.pkl")

# 5. Instantiate & load each TabNet model properly
MODELS = {}

# ADHD
m = TabNetClassifier()
m.load_model("adhd_model.zip")
MODELS["ADHD"] = m

# Anxiety
m = TabNetClassifier()
m.load_model("anxiety_model.zip")
MODELS["Anxiety"] = m

# Depression
m = TabNetClassifier()
m.load_model("depression_model.zip")
MODELS["Depression"] = m

# Personality Disorder
m = TabNetClassifier()
m.load_model("personality_model.zip")
MODELS["Personality Disorder"] = m

# ─── Helper to compute severity based on raw Q‑answers ─────────────────
def compute_severity(features: dict, model_name: str) -> str:
    # grab only the Q‑keys
    q_keys = [k for k in FEATURES[model_name] if k.startswith("Q")]
    total = sum(int(features[k]) for k in q_keys)
    if model_name == "ADHD":
        # 7 questions, each 0–4 → max 28
        if total <= 7:
            return "Mild"
        elif total <= 15:
            return "Moderate"
        else:
            return "High"
    elif model_name == "Anxiety":
        # 8 questions, 0–3 → max 24
        if total <= 6:
            return "Mild"
        elif total <= 14:
            return "Moderate"
        else:
            return "High"
    elif model_name == "Depression":
        # 10 questions, 0–3 → max 30
        if total <= 9:
            return "Mild"
        elif total <= 20:
            return "Moderate"
        else:
            return "High"
    else:
        if total <= 11:
            return "Mild"
        elif total <= 24:
            return "Moderate"
        else:
            return "High"


# 6. Internal helper to build & scale inputs
def _prepare(name: str, features: dict) -> np.ndarray:
    arr = np.array([[features[f] for f in FEATURES[name]]], dtype=np.float32)
    return SCALERS[name].transform(arr)

# ─── Updated prediction functions ──────────────────────────────────────
def predict_adhd(features: dict) -> tuple[str, str]:
    """Returns (diagnosis, severity) where severity is "" if No."""
    prob_yes = MODELS["ADHD"].predict_proba(_prepare("ADHD", features))[:,0][0]
    diag = "Likely ADHD" if prob_yes > THRESHOLDS["ADHD"] else "Unlikely ADHD"
    sev  = compute_severity(features, "ADHD") if diag == "Likely ADHD" else ""
    return diag, sev

def predict_anxiety(features: dict) -> tuple[str, str]:
    prob_yes = MODELS["Anxiety"].predict_proba(_prepare("Anxiety", features))[:,0][0]
    diag = "Likely Anxiety" if prob_yes > THRESHOLDS["Anxiety"] else "Unlikely Anxiety"
    sev  = compute_severity(features, "Anxiety") if diag == "Likely Anxiety" else ""
    return diag, sev

def predict_depression(features: dict) -> tuple[str, str]:
    prob_yes = MODELS["Depression"].predict_proba(_prepare("Depression", features))[:,0][0]
    diag = "Likely Depression" if prob_yes > THRESHOLDS["Depression"] else "Unlikely Depression"
    sev  = compute_severity(features, "Depression") if diag == "Likely Depression" else ""
    return diag, sev

def predict_personality(features: dict) -> tuple[str, str]:
    """
    Returns (diagnosis, severity) where:
      - diagnosis is one of PD_LABELS (e.g. "Borderline", "OCPD", …)
      - severity is "" if no disorder, otherwise computed via compute_severity
    """
    # 1) get raw model output index
    idx = MODELS["Personality Disorder"].predict(_prepare("Personality Disorder", features))[0]
    diag = PD_LABELS.get(idx, f"Unknown ({idx})")

    # 2) compute severity only for positive cases
    if diag.lower() != "no personality disorder":
        sev = compute_severity(features, "Personality Disorder")
    else:
        sev = ""

    return diag, sev
