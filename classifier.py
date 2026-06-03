from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

texts = [
    "AI and machine learning",
    "Football world cup",
    "Python programming",
    "Cricket tournament"
]

labels = [
    "Technology",
    "Sports",
    "Technology",
    "Sports"
]

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(texts)

model = MultinomialNB()

model.fit(X, labels)

def classify_text(text):

    x = vectorizer.transform([text])

    return model.predict(x)[0]