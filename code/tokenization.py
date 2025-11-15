import pandas as pd
import re  # Regular expressions for text cleaning

# 1️⃣ Load the dataset (Use the uploaded file name)
file_path = "myh17_eece490 x aeo (1) (1)(Sheet1).csv"  # Use the exact name as uploaded
df = pd.read_csv(file_path, encoding="ISO-8859-1")  # Load CSV file

# 2️⃣ Clean column names to remove extra spaces
df.columns = df.columns.str.strip()

# 3️⃣ Define a stopword list manually (since NLTK stopword download might not be available)
custom_stopwords = set([
    "i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours",
    "yourself", "yourselves", "he", "him", "his", "himself", "she", "her", "hers", "herself",
    "it", "its", "itself", "they", "them", "their", "theirs", "themselves", "what", "which",
    "who", "whom", "this", "that", "these", "those", "am", "is", "are", "was", "were", "be",
    "been", "being", "have", "has", "had", "having", "do", "does", "did", "doing", "a", "an",
    "the", "and", "but", "if", "or", "because", "as", "until", "while", "of", "at", "by",
    "for", "with", "about", "against", "between", "into", "through", "during", "before",
    "after", "above", "below", "to", "from", "up", "down", "in", "out", "on", "off", "over",
    "under", "again", "further", "then", "once", "here", "there", "when", "where", "why",
    "how", "all", "any", "both", "each", "few", "more", "most", "other", "some", "such",
    "no", "nor", "not", "only", "own", "same", "so", "than", "too", "very", "s", "t", "can",
    "will", "just", "don", "should", "now"
])

# 4️⃣ Define the text preprocessing function
def preprocess_text(text):
    """
    This function processes text by:
    - Converting to lowercase
    - Removing punctuation and special characters
    - Removing numbers
    - Tokenizing text
    - Removing stopwords
    """
    text = str(text).lower()  # Convert text to lowercase
    text = re.sub(r'\W', ' ', text)  # Remove punctuation and special characters
    text = re.sub(r'\d+', '', text)  # Remove numbers
    words = text.split()  # Tokenization (splitting text into words)
    words = [word for word in words if word not in custom_stopwords]  # Remove stopwords
    return words

# 5️⃣ Apply the preprocessing function to the text column
# Modify the column name based on your dataset
column_name = "Briefly describe your condition:"  # Change if necessary
if column_name in df.columns:
    df["Cleaned Tokenized Feelings"] = df[column_name].dropna().apply(preprocess_text)
else:
    print(f"⚠️ Column '{column_name}' not found in the dataset. Check column names!")

# 6️⃣ Save the cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

# 7️⃣ Show the first few results
df[["Briefly describe your condition:", "Cleaned Tokenized Feelings"]].head()
