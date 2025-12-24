import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib
import os
from preprocessing import clean_text

# Paths
DATA_PATH = "data/WELFake_Dataset.csv"
MODEL_PATH = "fake_news_model.pkl"
VECTORIZER_PATH = "tfidf_vectorizer.pkl"

def load_data():
    # Priority: ISOT > WELFake > Error
    path = "data/ISOT_Dataset.csv"
    if not os.path.exists(path):
        path = DATA_PATH # fallback
    
    if not os.path.exists(path):
        print(f"Dataset not found at {path}")
        return None
    
    print(f"Loading dataset from {path}...")
    df = pd.read_csv(path)
    print(f"Dataset loaded. Shape: {df.shape}")
    
    # Drop NaNs
    df = df.dropna(subset=['text', 'title'])
    
    # Combine title and text
    df['content'] = df['title'] + " " + df['text']
    
    return df

def train():
    df = load_data()
    if df is None:
        return

    print("Preprocessing text... (This might take a while)")
    # Using a smaller subset for quick testing if needed, or full dataset
    # df = df.sample(n=10000, random_state=42) # Uncomment for faster testing
    
    # Apply simple cleaning or skip strict lemmatization for speed if dataset is huge.
    # The clean_text function is imported.
    # For speed with huge datasets, sometimes simple lowercasing is enough for baseline.
    # But let's use the cleaner.
    df['content_cleaned'] = df['content'].apply(clean_text)
    
    X = df['content_cleaned']
    y = df['label'] # 0 = Fake, 1 = Real (Check dataset specific labels)
    
    # Check WELFake labels: 1=Real, 0=Fake? Or vice versa?
    # Source says: 0 for fake, 1 for real.
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Vectorizing...")
    vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')
    tfidf_train = vectorizer.fit_transform(X_train)
    tfidf_test = vectorizer.transform(X_test)
    
    print("Training Model (PassiveAggressiveClassifier)...")
    pac = PassiveAggressiveClassifier(max_iter=50)
    pac.fit(tfidf_train, y_train)
    
    print("Evaluating...")
    y_pred = pac.predict(tfidf_test)
    score = accuracy_score(y_test, y_pred)
    print(f'Accuracy: {score*100:.2f}%')
    print(classification_report(y_test, y_pred))
    
    # Save artifacts
    print("Saving model and vectorizer...")
    joblib.dump(pac, MODEL_PATH)
    joblib.dump(vectorizer, VECTORIZER_PATH)
    print("Done!")

if __name__ == "__main__":
    try:
        train()
    except Exception as e:
        print(f"An error occurred: {e}")
