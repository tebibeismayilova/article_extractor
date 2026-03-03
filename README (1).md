# 🔍 Article Fact Extractor Bot

A local AI-powered web app that extracts **verified facts**, **key entities**, and the **main topic** from any article — given a URL or pasted text.

Runs fully offline using **Ollama** (no API key, no cost).

---

## ✨ Features

- 🔗 Analyze articles by **URL** or **pasted text**
- 🤖 Powered by **Ollama** (runs locally on your machine)
- 📋 Extracts **facts** with confidence levels (high / medium / low)
- 🏷️ Identifies **key entities** (people, organizations, places)
- ⚡ **Async** FastAPI backend for fast responses
- 🐳 **Docker** support — one command to run everything

---

## 🖥️ Preview

```
┌─────────────────────────────────────────────┐
│ 🔍 Article Fact Extractor                   │
│ [🔗 URL] [📝 Paste Text]                    │
│ ┌─────────────────────────────────────────┐ │
│ │ https://...                             │ │
│ └─────────────────────────────────────────┘ │
│ [ Analyze Article ]                         │
│                                             │
│  Main Topic                                 │
│  Climate summit results in new agreements   │
│                                             │
│  Key Entities                               │
│  [Biden] [UN] [Paris] [John Kerry]          │
│                                             │
│  Extracted Facts                            │
│  │ Leaders agreed to cut emissions by 50%  │
│  │ About: world leaders        [HIGH]      │
└─────────────────────────────────────────────┘
```

---

## 🗂️ Project Structure

```
article_bot/
├── main.py              # FastAPI app & routes
├── analyzer.py          # Ollama AI fact extraction
├── scraper.py           # URL fetcher & text cleaner
├── models.py            # Pydantic data models
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker image
├── docker-compose.yml   # Docker Compose (app + Ollama)
└── static/
    └── index.html       # Web UI
```

---

## 🚀 Quick Start

### Option A — Run Locally

**1. Install Ollama**

- Windows/Mac: Download from [https://ollama.com/download](https://ollama.com/download)
- Linux: `curl -fsSL https://ollama.com/install.sh | sh`

**2. Pull a model**

```bash
ollama pull llama3.2
```

**3. Clone & install**

```bash
git clone https://github.com/YOUR_USERNAME/article-fact-extractor.git
cd article-fact-extractor
pip install -r requirements.txt
```

**4. Run**

```bash
uvicorn main:app --reload
```

**5. Open browser**

```
http://localhost:8000
```

---

### Option B — Run with Docker

> Make sure [Docker Desktop](https://www.docker.com/products/docker-desktop/) is installed.

```bash
git clone https://github.com/YOUR_USERNAME/article-fact-extractor.git
cd article-fact-extractor

# Start everything (Ollama + App)
docker-compose up --build
```

Then pull the model inside the Ollama container:

```bash
docker exec -it ollama ollama pull llama3.2
```

Open browser: `http://localhost:8000`

---

## 🤖 Switching Models

Edit `analyzer.py` and change the `MODEL` variable:

```python
MODEL = "llama3.2"      # default  (~2GB)
MODEL = "mistral"       # better   (~4GB)
MODEL = "gemma3"        # good     (~3GB)
MODEL = "llama3.1:8b"   # best     (~5GB)
```

Then pull your chosen model:

```bash
ollama pull mistral
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI + Python 3.10 |
| AI | Ollama (local LLM) |
| HTTP client | httpx (async) |
| HTML parser | BeautifulSoup4 |
| Data validation | Pydantic |
| Frontend | Vanilla HTML/CSS/JS |
| Container | Docker + Docker Compose |

---

## 📡 API

### `POST /analyze`

**Request:**
```json
{ "url": "https://example.com/article" }
// or
{ "text": "Paste your article text here..." }
```

**Response:**
```json
{
  "title": "Article Title",
  "source_type": "url",
  "word_count": 842,
  "main_topic": "A summary of what the article is about",
  "key_entities": ["Entity1", "Entity2"],
  "facts": [
    {
      "claim": "A specific verifiable fact",
      "subject": "who or what it's about",
      "confidence": "high"
    }
  ]
}
```

---

## 📄 License

MIT License — free to use, modify, and distribute.
