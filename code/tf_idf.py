import pandas as pd
import re
import string
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from nltk.corpus import stopwords

# Download stopwords if not already present
nltk.download('stopwords')

# Correct file path
file_path = "/content/myh17_eece490 x aeo.csv"  # Update if needed

# Load dataset with the correct encoding (ISO-8859-1)
df = pd.read_csv(file_path, encoding="ISO-8859-1")

# Check available column names
print("Available Columns:", df.columns.tolist())

# Correct column name (ensure it matches exactly)
column_name = "Briefly describe your condition:"  # Update if needed

# Ensure column exists
if column_name not in df.columns:
    raise ValueError(f"Column '{column_name}' not found in dataset!")

# Convert column to string and handle missing values
df[column_name] = df[column_name].astype(str).fillna('')

# Function to preprocess text data
def preprocess_text(text):
    text = text.lower()  # Convert to lowercase
    text = re.sub(r'\d+', '', text)  # Remove numbers
    text = text.translate(str.maketrans('', '', string.punctuation))  # Remove punctuation
    text = text.strip()  # Remove leading/trailing whitespace
    text = " ".join([word for word in text.split() if word not in stopwords.words('english')])  # Remove stopwords
    return text

# Apply text preprocessing
df['cleaned_text'] = df[column_name].apply(preprocess_text)

# TF-IDF Vectorization
vectorizer = TfidfVectorizer(max_features=5000)  # Limit to top 5000 words
tfidf_matrix = vectorizer.fit_transform(df['cleaned_text'])

# Convert to DataFrame for better visualization
tfidf_df = pd.DataFrame(tfidf_matrix.toarray(), columns=vectorizer.get_feature_names_out())

# Display the first few rows of the TF-IDF matrix
print("\nTF-IDF Matrix Sample:")
print(tfidf_df.head())

import pandas as pd
from google.colab import files

# Define filenames
csv_filename = "TF-IDF.csv"
excel_filename = "TF-IDF.xlsx"
pickle_filename = "TF-IDF.pkl"

# Combine original text + TF-IDF scores
final_output = pd.concat([df[column_name], tfidf_df], axis=1)

# Save as CSV
final_output.to_csv(csv_filename, index=False)

# Save as Excel
final_output.to_excel(excel_filename, index=False)

# Save as Pickle (for Python loading)
final_output.to_pickle(pickle_filename)

print("✅ Files saved successfully!")

