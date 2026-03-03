import json
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from models import AnalyzeRequest, AnalysisResult, Fact
from scraper import fetch_article_from_url
from analyzer import analyze_article

app = FastAPI(title="Article Fact Extraction Bot")

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def root():
    return FileResponse("static/index.html")


@app.post("/analyze", response_model=AnalysisResult)
async def analyze(request: AnalyzeRequest):

    # ── 1. Validate input ──────────────────────────────────────────────────
    if not request.url and not request.text:
        raise HTTPException(status_code=400, detail="Provide either a URL or text.")

    # ── 2. Get article text ────────────────────────────────────────────────
    if request.url:
        try:
            article = await fetch_article_from_url(request.url)
        except httpx.TimeoutException:
            raise HTTPException(status_code=408, detail="URL took too long to respond.")
        except httpx.HTTPStatusError as e:
            raise HTTPException(status_code=502, detail=f"URL returned error {e.response.status_code}.")
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Could not fetch URL: {str(e)}")

        title       = article["title"]
        text        = article["text"]
        word_count  = article["word_count"]
        source_type = "url"
    else:
        title       = "Pasted Article"
        text        = request.text
        word_count  = len(text.split())
        source_type = "text"

    # ── 3. Validate content ────────────────────────────────────────────────
    if word_count < 50:
        raise HTTPException(
            status_code=422,
            detail=f"Article too short ({word_count} words). Minimum is 50 words."
        )

    # ── 4. Analyze with Ollama ─────────────────────────────────────────────
    try:
        result = await analyze_article(text)
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="AI returned an invalid response. Try again.")
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

    # ── 5. Build and return response ───────────────────────────────────────
    facts = [Fact(**f) for f in result.get("facts", [])]

    return AnalysisResult(
        title        = title,
        source_type  = source_type,
        word_count   = word_count,
        facts        = facts,
        key_entities = result.get("key_entities", []),
        main_topic   = result.get("main_topic", "")
    )
