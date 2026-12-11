from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib

app = FastAPI(title="PhishGuard AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://serene-rabanadas-09b4d4.netlify.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = joblib.load("phishguard_model.pkl")
vectorizer = joblib.load("phishguard_vectorizer.pkl")

class EmailRequest(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "PhishGuard AI API is running"}

@app.post("/analyze")
def analyze_email(request: EmailRequest):
    email_text = request.text
    X = vectorizer.transform([email_text])
    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0]

    return {
        "prediction": int(prediction),
        "label": "Phishing" if prediction == 1 else "Legitimate",
        "phishing_probability": round(float(probability[1]), 4),
        "legitimate_probability": round(float(probability[0]), 4)
    }