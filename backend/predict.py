from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import joblib
import os
import sys
import os

# Ensure model directory and site-packages are accessible
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'model'))
site_packages = os.path.expanduser('~') + "\\AppData\\Roaming\\Python\\Python313\\site-packages"
if site_packages not in sys.path:
    sys.path.append(site_packages)

from preprocessing import clean_text

router = APIRouter()

MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'fake_news_model.pkl')
VECTORIZER_PATH = os.path.join(os.path.dirname(__file__), '..', 'tfidf_vectorizer.pkl')

model = None
vectorizer = None

def load_model():
    global model, vectorizer
    try:
        if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
            model = joblib.load(MODEL_PATH)
            vectorizer = joblib.load(VECTORIZER_PATH)
            print("Model and Vectorizer loaded successfully.")
        else:
            print("Model files not found. Please train the model first.")
    except Exception as e:
        print(f"Error loading model: {e}")

# Load on startup
load_model()

class NewsInput(BaseModel):
    title: str
    text: str


from duckduckgo_search import DDGS
import numpy as np

# List of trusted news domains
TRUSTED_DOMAINS = [
    "reuters.com", "apnews.com", "bbc.com", "cnn.com", "nytimes.com", 
    "thehindu.com", "ndtv.com", "indianexpress.com", "timesofindia.indiatimes.com",
    "hindustantimes.com", "livemint.com", "economictimes.indiatimes.com",
    "theguardian.com", "washingtonpost.com", "aljazeera.com", "news.google.com"
]

def search_verification(query):
    try:
        results = []
        with DDGS() as ddgs:
            # Get top 5 results
            results = list(ddgs.text(query, max_results=5))
            
        verified_sources = []
        for r in results:
            link = r.get('href', '')
            title = r.get('title', '')
            for domain in TRUSTED_DOMAINS:
                if domain in link:
                    verified_sources.append({"source": domain, "title": title, "link": link})
                    break # One trusted domain is enough per result
                    
        return verified_sources
    except Exception as e:
        print(f"Search error: {e}")
        return []

@router.post("/predict")
def predict_news(input_data: NewsInput):
    global model, vectorizer
    if model is None or vectorizer is None:
        load_model()
        if model is None:
            raise HTTPException(status_code=500, detail="Model is not loaded.")
    
    content = input_data.title + " " + input_data.text
    cleaned_content = clean_text(content)
    
    tfidf_content = vectorizer.transform([cleaned_content])
    prediction = model.predict(tfidf_content)[0]
    
    # Calculate confidence
    confidence = 0.0
    try:
        decision = model.decision_function(tfidf_content)[0]
        confidence = 1 / (1 + np.exp(-decision))
        # If model predicts FAKE (0), confidence of being REAL (1) is low (<0.5)
        # We want to display confidence in the PREDICTION.
        # If predict 1, confidence is prob.
        # If predict 0, confidence is 1 - prob.
        if prediction == 0:
            confidence = 1 - confidence
    except:
        confidence = 0.5 

    ml_result = "REAL" if prediction == 1 else "FAKE"
    formatted_confidence = round(confidence * 100, 2)
    
    # 2. Live Verification (Fact Check)
    # Search only the title for verified sources
    verified_sources = search_verification(input_data.title)
    is_verified = len(verified_sources) > 0
    
    final_decision = ml_result
    message = "Analysis based on writing style."
    
    if is_verified:
        final_decision = "REAL" # Override if found in trusted sources
        message = f"Verified by trusted sources ({len(verified_sources)} found)."
        formatted_confidence = 99.9 # High confidence if verified
    elif ml_result == "FAKE":
         message = "Flagged as potential fake news based on patterns."
    else:
         message = "Seemingly legit writing style, but no direct verification found."

    return {
        "prediction": final_decision,
        "confidence": formatted_confidence,
        "message": message,
        "verified_sources": verified_sources[:3], # Return top 3
        "raw_prediction": int(prediction)
    }
