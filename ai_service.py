import os
import json
import httpx
from typing import Optional

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama-3.3-70b-versatile"


async def call_groq(prompt: str, system: str) -> str:
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.3,
        "max_tokens": 1500,
    }
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(GROQ_URL, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]


async def analyze_text(text: str) -> dict:
    system_prompt = """You are an expert Arabic/English text analyst.
Analyze the text and return ONLY valid JSON, no extra text:
{
  "summary": "2-3 sentence summary in the same language as input",
  "sentiment": "positive | negative | neutral",
  "sentiment_score": 0.85,
  "keywords": ["keyword1", "keyword2", "keyword3", "keyword4", "keyword5"],
  "entities": {
    "persons": [],
    "organizations": [],
    "locations": [],
    "dates": []
  },
  "language_detected": "ar | en | mixed",
  "key_topics": ["topic1", "topic2", "topic3"]
}"""

    result_text = await call_groq(text, system_prompt)
    cleaned = result_text.strip()
    if "```" in cleaned:
        parts = cleaned.split("```")
        cleaned = parts[1] if len(parts) > 1 else cleaned
        if cleaned.startswith("json"):
            cleaned = cleaned[4:]
    result = json.loads(cleaned.strip())
    result["word_count"] = len(text.split())
    return result


async def summarize_text(text: str, length: str = "medium") -> dict:
    length_map = {"short": "one sentence only", "medium": "2-3 sentences", "long": "a full paragraph"}
    instruction = length_map.get(length, "2-3 sentences")

    system_prompt = f"""Summarize the following text in {instruction}.
Return ONLY valid JSON:
{{
  "summary": "the summary here",
  "original_word_count": 0,
  "summary_word_count": 0,
  "compression_ratio": 0.0
}}"""

    result_text = await call_groq(text, system_prompt)
    cleaned = result_text.strip()
    if "```" in cleaned:
        parts = cleaned.split("```")
        cleaned = parts[1] if len(parts) > 1 else cleaned
        if cleaned.startswith("json"):
            cleaned = cleaned[4:]
    result = json.loads(cleaned.strip())
    result["original_word_count"] = len(text.split())
    result["summary_word_count"] = len(result.get("summary", "").split())
    orig = result["original_word_count"]
    result["compression_ratio"] = round(result["summary_word_count"] / orig, 2) if orig else 0
    return result


async def extract_entities(text: str) -> dict:
    system_prompt = """Extract named entities from the text.
Return ONLY valid JSON:
{
  "persons": [],
  "organizations": [],
  "locations": [],
  "dates": [],
  "numbers": [],
  "emails": [],
  "phones": []
}"""

    result_text = await call_groq(text, system_prompt)
    cleaned = result_text.strip()
    if "```" in cleaned:
        parts = cleaned.split("```")
        cleaned = parts[1] if len(parts) > 1 else cleaned
        if cleaned.startswith("json"):
            cleaned = cleaned[4:]
    return json.loads(cleaned.strip())