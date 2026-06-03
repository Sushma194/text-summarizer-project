import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# ---------------------------
# SAMPLE TRAINING DATA
# (Replace with your dataset later)
# ---------------------------
texts = [
    "football match was exciting",
    "government passed new law",
    "new AI technology released",
    "cricket world cup final match",
    "election results announced",
]

labels = [
    "sports",
    "politics",
    "technology",
    "sports",
    "politics"
]

# ---------------------------
# VECTORIZE TEXT
# ---------------------------
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

# ---------------------------
# TRAIN MODEL
# ---------------------------
model = LogisticRegression()
model.fit(X, labels)

# ---------------------------
# SAVE MODEL FILES
# ---------------------------
os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/trained_model.pkl")
joblib.dump(vectorizer, "models/vectorizer.pkl")

print("✅ Model trained and saved successfully!")