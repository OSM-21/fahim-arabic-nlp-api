# 🤖 Arabic Document Intelligence API

AI-powered REST API for Arabic & English text analysis — built for enterprise use cases.

## ✨ Features

| Endpoint | Description |
|----------|-------------|
| `POST /api/v1/analyze` | Full analysis: summary, sentiment, keywords, entities |
| `POST /api/v1/summarize` | Smart summarization (short/medium/long) |
| `POST /api/v1/entities` | Named Entity Recognition (NER) |

## 🚀 Quick Start

### Local Development

```bash
# 1. Clone the repo
git clone https://github.com/OSM-21/arabic-doc-intelligence
cd arabic-doc-intelligence

# 2. Set environment variables
cp .env.example .env
# Add your GROQ_API_KEY to .env

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run
uvicorn app.main:app --reload
```

### Docker

```bash
docker build -t arabic-doc-api .
docker run -p 8000:8000 -e GROQ_API_KEY=your_key arabic-doc-api
```

## 📖 API Usage

### Analyze Text
```bash
curl -X POST "http://localhost:8000/api/v1/analyze" \
  -H "Content-Type: application/json" \
  -d '{"text": "أرامكو السعودية هي أكبر شركة نفط في العالم وتساهم بشكل كبير في اقتصاد المملكة"}'
```

### Response
```json
{
  "success": true,
  "data": {
    "summary": "النص يتحدث عن أرامكو السعودية ودورها الاقتصادي",
    "sentiment": "positive",
    "sentiment_score": 0.9,
    "keywords": ["أرامكو", "نفط", "اقتصاد", "المملكة"],
    "entities": {
      "organizations": ["أرامكو السعودية"],
      "locations": ["المملكة العربية السعودية"]
    },
    "language_detected": "ar",
    "word_count": 15
  }
}
```

## 🏗️ Tech Stack

- **Framework:** FastAPI (Python)
- **AI Model:** Llama 3.3 via Groq API
- **Deployment:** AWS Lambda + API Gateway
- **Container:** Docker

## ☁️ AWS Deployment

```bash
# Coming in v2 — AWS Lambda + API Gateway
```

## 👤 Author

**Osama Ali Mahnashi** — AI Engineer  
[LinkedIn](https://linkedin.com/in/osama-mahnashi) | [GitHub](https://github.com/OSM-21)