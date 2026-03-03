import httpx
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; ArticleBot/1.0)"
}

async def fetch_article_from_url(url: str) -> dict:
    async with httpx.AsyncClient(timeout=15.0, headers=HEADERS) as client:
        response = await client.get(url, follow_redirects=True)
        response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Remove junk
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()

    # Title
    title = soup.find("title")
    title_text = title.get_text(strip=True) if title else "Unknown Title"

    # Main content — priority: article > main > body
    content = soup.find("article") or soup.find("main") or soup.body
    raw_text = content.get_text(separator="\n", strip=True) if content else ""

    # Clean lines
    lines = [line.strip() for line in raw_text.splitlines() if len(line.strip()) > 20]
    clean_text = "\n".join(lines)

    return {
        "title": title_text,
        "text": clean_text,
        "word_count": len(clean_text.split())
    }
