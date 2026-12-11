import csv
import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

csv_path = "../dataset/phishing_legit_dataset_KD_10000.csv"

texts = []
labels = []

with open(csv_path, "r", encoding="utf-8", errors="ignore") as file:
    reader = csv.DictReader(file)
    print("Columns:", reader.fieldnames)

    for row in reader:
        text = (row.get("text") or "").strip()
        label = (row.get("label") or "").strip()

        if text and label in ("0", "1"):
            texts.append(text)
            labels.append(int(label))

print("Rows:", len(texts))
print("Legitimate emails:", labels.count(0))
print("Phishing emails:", labels.count(1))

X_train, X_test, y_train, y_test = train_test_split(
    texts,
    labels,
    test_size=0.2,
    random_state=42,
    stratify=labels
)

vectorizer = TfidfVectorizer(
    max_features=5000,
    stop_words="english",
    lowercase=True,
    ngram_range=(1, 2)
)

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(X_train_tfidf, y_train)

predictions = model.predict(X_test_tfidf)

print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

output_folder = "../phishguard-frontend/phishguard-backend"
os.makedirs(output_folder, exist_ok=True)

joblib.dump(
    model,
    os.path.join(output_folder, "phishguard_model.pkl")
)

joblib.dump(
    vectorizer,
    os.path.join(output_folder, "phishguard_vectorizer.pkl")
)

print("Model saved in backend folder")