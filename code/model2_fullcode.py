import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Load the ADHD dataset
anxiety_data = pd.read_excel('/content/490proj-Anxiety4000-Model2.xlsx')

# Check the first few rows to verify the data
print(anxiety_data.head())



from sklearn.preprocessing import LabelEncoder

# Make sure all values are cleaned and string type
anxiety_data['Label'] = anxiety_data['Label'].astype(str).str.strip().str.title()

# Apply LabelEncoder to the full column
label_encoder = LabelEncoder()
anxiety_data['Label'] = label_encoder.fit_transform(anxiety_data['Label'])

# Check the mapping
print(dict(zip(label_encoder.classes_, label_encoder.transform(label_encoder.classes_))))



# Check the column names to verify the correct column name for 'Label'
print(anxiety_data.columns)

# Display the rows from 80 to 100 to check if the 'Label' column is encoded correctly
print(anxiety_data.loc[1:, ['Label']])

# Check the unique values in the 'Label' column between rows 80 and 100 to confirm the encoding
print(anxiety_data.loc[1:, 'Label'].unique())

# Check for missing values in the dataset
missing_values = anxiety_data.isnull().sum()

# Display the columns with missing values and the number of missing values
print(missing_values)

from sklearn.preprocessing import StandardScaler

# Define feature columns (everything except the label)
X = anxiety_data.drop(columns=['Label'])
y = anxiety_data['Label']  # Already encoded as 0/1

# Apply standardization
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# (Optional) Convert back to DataFrame to view
import pandas as pd
X_scaled_df = pd.DataFrame(X_scaled, columns=X.columns)
X_scaled_df.head()


from sklearn.model_selection import train_test_split
import numpy as np

# First: split off the 15% test set
X_temp, X_test, y_temp, y_test = train_test_split(
    X_scaled, y, test_size=0.15, random_state=42)

# Then: split the remaining 85% into 70% train, 15% val
X_train, X_val, y_train, y_val = train_test_split(
    X_temp, y_temp, test_size=0.1765, random_state=42)  # 0.1765 * 85% ≈ 15%

# Ensure all are NumPy arrays with correct types
X_train = np.array(X_train).astype(np.float32)
X_val = np.array(X_val).astype(np.float32)
X_test = np.array(X_test).astype(np.float32)

y_train = np.array(y_train).astype(int)
y_val = np.array(y_val).astype(int)
y_test = np.array(y_test).astype(int)

# Confirm shapes
print("Train:", X_train.shape, y_train.shape)
print("Val:  ", X_val.shape, y_val.shape)
print("Test: ", X_test.shape, y_test.shape)


!pip install pytorch-tabnet



from pytorch_tabnet.tab_model import TabNetClassifier
from sklearn.metrics import accuracy_score, classification_report
import numpy as np

# Convert data to numpy arrays (TabNet requires numpy)
X_train_tab = np.array(X_train)
y_train_tab = np.array(y_train)
X_val_tab = np.array(X_val)
y_val_tab = np.array(y_val)
X_test_tab = np.array(X_test)
y_test_tab = np.array(y_test)

# Initialize TabNet model
tabnet_model = TabNetClassifier(verbose=1, seed=42)

# Train the model
tabnet_model.fit(
    X_train_tab, y_train_tab,
    eval_set=[(X_val_tab, y_val_tab)],
    eval_name=['val'],
    eval_metric=['accuracy'],
    max_epochs=100,
    patience=15,
    batch_size=64,
    virtual_batch_size=16,
)


# Predict probabilities instead of hard classes
y_pred_probs = tabnet_model.predict_proba(X_test_tab)[:, 1]

# Use a softer threshold like 0.5
y_pred_tabnet = (y_pred_probs > 0.5).astype(int)

# Evaluate
acc = accuracy_score(y_test_tab, y_pred_tabnet)
print(f"TabNet Accuracy (Threshold 0.5): {acc:.4f}")
print(classification_report(y_test_tab, y_pred_tabnet))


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
df = pd.read_excel('/content/Personality_Disorder_Dataset_10000.xlsx')  # or your merged dataset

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
# ⚖️ Step 5: Compute Class Weights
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



import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Load the ADHD dataset
adhd_data = pd.read_excel('/content/ADHD_Full_5000_Distribution_Balanced.xlsx')

# Check the first few rows to verify the data
print(adhd_data.head())



from sklearn.preprocessing import LabelEncoder

# Make sure all values are cleaned and string type
adhd_data['Label'] = adhd_data['Label'].astype(str).str.strip().str.title()

# Apply LabelEncoder to the full column
label_encoder = LabelEncoder()
adhd_data['Label'] = label_encoder.fit_transform(adhd_data['Label'])

# Check the mapping
print(dict(zip(label_encoder.classes_, label_encoder.transform(label_encoder.classes_))))



# Check the column names to verify the correct column name for 'Label'
print(adhd_data.columns)

# Display the rows from 80 to 100 to check if the 'Label' column is encoded correctly
print(adhd_data.loc[1:, ['Label']])

# Check the unique values in the 'Label' column between rows 80 and 100 to confirm the encoding
print(adhd_data.loc[1:, 'Label'].unique())

# Check for missing values in the dataset
missing_values = adhd_data.isnull().sum()

# Display the columns with missing values and the number of missing values
print(missing_values)

from sklearn.preprocessing import StandardScaler

# Define feature columns (everything except the label)
X = adhd_data.drop(columns=['Label'])
y = adhd_data['Label']  # Already encoded as 0/1

# Apply standardization
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# (Optional) Convert back to DataFrame to view
import pandas as pd
X_scaled_df = pd.DataFrame(X_scaled, columns=X.columns)
X_scaled_df.head()


from sklearn.model_selection import train_test_split
import numpy as np

# First: split off the 15% test set
X_temp, X_test, y_temp, y_test = train_test_split(
    X_scaled, y, test_size=0.15, random_state=42)

# Then: split the remaining 85% into 70% train, 15% val
X_train, X_val, y_train, y_val = train_test_split(
    X_temp, y_temp, test_size=0.1765, random_state=42)  # 0.1765 * 85% ≈ 15%

# Ensure all are NumPy arrays with correct types
X_train = np.array(X_train).astype(np.float32)
X_val = np.array(X_val).astype(np.float32)
X_test = np.array(X_test).astype(np.float32)

y_train = np.array(y_train).astype(int)
y_val = np.array(y_val).astype(int)
y_test = np.array(y_test).astype(int)

# Confirm shapes
print("Train:", X_train.shape, y_train.shape)
print("Val:  ", X_val.shape, y_val.shape)
print("Test: ", X_test.shape, y_test.shape)


!pip install pytorch-tabnet



from pytorch_tabnet.tab_model import TabNetClassifier
from sklearn.metrics import accuracy_score, classification_report
import numpy as np

# Convert data to numpy arrays (TabNet requires numpy)
X_train_tab = np.array(X_train)
y_train_tab = np.array(y_train)
X_val_tab = np.array(X_val)
y_val_tab = np.array(y_val)
X_test_tab = np.array(X_test)
y_test_tab = np.array(y_test)

# Initialize TabNet model
tabnet_model = TabNetClassifier(verbose=1, seed=42)

# Train the model
tabnet_model.fit(
    X_train_tab, y_train_tab,
    eval_set=[(X_val_tab, y_val_tab)],
    eval_name=['val'],
    eval_metric=['accuracy'],
    max_epochs=100,
    patience=15,
    batch_size=64,
    virtual_batch_size=16,
)


# Predict probabilities instead of hard classes
y_pred_probs = tabnet_model.predict_proba(X_test_tab)[:, 1]

# Use a softer threshold like 0.5
y_pred_tabnet = (y_pred_probs > 0.5).astype(int)

# Evaluate
acc = accuracy_score(y_test_tab, y_pred_tabnet)
print(f"TabNet Accuracy (Threshold 0.5): {acc:.4f}")
print(classification_report(y_test_tab, y_pred_tabnet))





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
df = pd.read_excel('/content/490proj-Finalized_Depression_Data-Model2.xlsx')  # or your merged dataset

# Clean label formatting
df['Label'] = df['Label'].astype(str).str.strip().str.title()

# Encode labels
le = LabelEncoder()
df['Label'] = le.fit_transform(df['Label'])

# Identify question and time columns
q_cols = [col for col in df.columns if col.startswith("Q")]
t_cols = [col for col in df.columns if col.startswith("Time_")]

# Feature engineering
df['Consistency'] = df[q_cols].std(axis=1)
df['Mean_Q'] = df[q_cols].mean(axis=1)
df['Max_Time'] = df[t_cols].max(axis=1)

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
# ⚖️ Step 5: Compute Class Weights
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
y_pred_probs = tabnet_model.predict_proba(X_test)[:, 1]
y_pred = (y_pred_probs > 0.45).astype(int)  # Use lower threshold to increase recall

# Accuracy & report
acc = accuracy_score(y_test, y_pred)
print(f"\n✅ Final TabNet Accuracy: {acc:.4f}")
print("\n📋 Classification Report:\n")
print(classification_report(y_test, y_pred))
