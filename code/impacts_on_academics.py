import pandas as pd
import numpy as np
import torch
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.utils import class_weight
from pytorch_tabnet.tab_model import TabNetClassifier
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt

# --------------------------------------
# 📊 Step 3: Load and Preprocess Data
# --------------------------------------
# Load dataset
df = pd.read_excel('/content/490proj-Finalized_PersonalityDisorder_Data-Model2.xlsx')  # or your merged dataset

# Clean label formatting
df['Label'] = df['Label'].astype(str).str.strip().str.title()

# Encode labels
le = LabelEncoder()
df['Label'] = le.fit_transform(df['Label'])

# Identify question and time columns
q_cols = [col for col in df.columns if col.startswith("Q")]
t_cols = [col for col in df.columns if col.startswith("Time_")]



# Split X and y
X = df.drop(columns=["Label"])
y = df["Label"]

# Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# --------------------------------------
# 🔀 Step 4: Train/Test Split
# --------------------------------------
X_temp, X_test, y_temp, y_test = train_test_split(X_scaled, y, test_size=0.15, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(X_temp, y_temp, test_size=0.1765, random_state=42)  # ~15%

# Convert to numpy float32
X_train = np.array(X_train).astype(np.float32)
X_val = np.array(X_val).astype(np.float32)
X_test = np.array(X_test).astype(np.float32)
y_train = np.array(y_train).astype(int)
y_val = np.array(y_val).astype(int)
y_test = np.array(y_test).astype(int)

# --------------------------------------
# ⚖ Step 5: Compute Class Weights
# --------------------------------------
weights = class_weight.compute_class_weight(class_weight='balanced', classes=np.unique(y_train), y=y_train)
class_weights = dict(enumerate(weights))

# --------------------------------------
# 🧠 Step 6: Initialize TabNet
# --------------------------------------
tabnet_model = TabNetClassifier(
    n_d=32, n_a=32,
    n_steps=5,
    gamma=1.5,
    lambda_sparse=1e-4,
    optimizer_fn=torch.optim.Adam,
    optimizer_params=dict(lr=0.02),
    seed=42,
    verbose=1
)

# --------------------------------------
# 🚀 Step 7: Train Model
# --------------------------------------
tabnet_model.fit(
    X_train, y_train,
    eval_set=[(X_val, y_val)],
    eval_name=['val'],
    eval_metric=['accuracy'],
    max_epochs=200,
    patience=20,
    batch_size=256,
    virtual_batch_size=64,
    num_workers=0,
    drop_last=False,
    weights=class_weights
)

# --------------------------------------
# 📈 Step 8: Evaluate Model
# --------------------------------------
# For multi-class: directly get predicted class (highest probability)
y_pred = tabnet_model.predict(X_test)

# Accuracy & report
acc = accuracy_score(y_test, y_pred)
print(f"\n✅ Final TabNet Accuracy: {acc:.4f}")
print("\n📋 Classification Report:\n")
print(classification_report(y_test, y_pred, target_names=le.classes_))