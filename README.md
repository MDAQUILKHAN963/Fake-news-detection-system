# Veritas AI - Fake News Detection System 🛡️

**Veritas AI** is an advanced misinformation detection system that combines traditional Machine Learning with real-time web verification to provide a comprehensive credibility score for news articles.

![Veritas AI Dashboard](./docs/screenshot.png) <!-- meaningful placeholder -->

## 🚀 Features

*   **🧠 Dual-Layer Analysis**:
    1.  **ML Engine**: Uses `TF-IDF` vectorization and a `PassiveAggressiveClassifier` to detect linguistic patterns typical of fake news (sensationalism, etc.).
    2.  **Live Verification**: Cross-references headlines with trusted global news sources (Reuters, BBC, NDTV, etc.) in real-time.
*   **⚡ Real-Time Performance**: Powered by a high-performance **FastAPI** backend.
*   **🎨 Professional UI**: Modern **React** frontend with TailwindCSS, featuring glassmorphism design, animated confidence meters, and source verification cards.
*   **📚 Scaled Knowledge**: Trained on the ISOT dataset (44,000+ real and fake news articles).

## 🛠️ Tech Stack

*   **Backend**: Python, FastAPI, Scikit-learn, NLTK, DuckDuckGo Search.
*   **Frontend**: React.js, Vite, TailwindCSS, Framer Motion, Lucide Icons.
*   **Deployment**: Ready for Render (Backend) and Vercel (Frontend).

## 📦 Installation

### Backend
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn backend.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## ☁️ Deployment

### Backend (Render)
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn -w 4 -k uvicorn.workers.UvicornWorker backend.main:app`

### Frontend (Vercel)
- Set Environment Variable: `VITE_API_URL` = Your Backend URL.
