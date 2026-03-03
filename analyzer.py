import json
import re
from ollama import AsyncClient

MODEL = "llama3.2"  

client = AsyncClient()  # connects to localhost:11434

SYSTEM_PROMPT = """You are a precise fact extraction engine.
Extract facts from articles and respond ONLY with valid JSON.
No explanations. No markdown. No extra text. Just the JSON object."""

USER_PROMPT = """Analyze this article and extract facts.

Article:
\"\"\"
{text}
\"\"\"

Respond ONLY with this exact JSON structure:
{{
  "main_topic": "one sentence describing what this article is about",
  "key_entities": ["Person/Org/Place 1", "Person/Org/Place 2"],
  "facts": [
    {{
      "claim": "a specific verifiable fact from the article",
      "subject": "who or what this fact is about",
      "confidence": "high"
    }}
  ]
}}

Rules:
- facts: maximum 8, only verifiable claims (not opinions)
- confidence: "high" = stated directly, "medium" = implied, "low" = uncertain
- key_entities: people, organizations, locations mentioned
- Return ONLY the JSON. Nothing else."""


def extract_json(raw: str) -> dict:
    #direct parse first
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        pass

    
    cleaned = re.sub(r"```json|```", "", raw).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass

    # Find JSON block with regex
    match = re.search(r"\{.*\}", cleaned, re.DOTALL)
    if match:
        return json.loads(match.group())

    raise ValueError(f"No valid JSON found in model response: {raw[:300]}")


async def analyze_article(text: str) -> dict:
    # Truncate if too long
    if len(text) > 12000:
        text = text[:12000] + "\n...[truncated]"

    response = await client.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": USER_PROMPT.format(text=text)}
        ]
    )

    raw = response["message"]["content"].strip()
    return extract_json(raw)
