from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from app.services.ai_service import analyze_text, summarize_text, extract_entities

router = APIRouter()


class TextInput(BaseModel):
    text: str = Field(..., min_length=10, max_length=5000, description="النص المراد تحليله")
    language: Optional[str] = Field(default="auto", description="ar | en | auto")


class SummarizeInput(BaseModel):
    text: str = Field(..., min_length=10, max_length=10000)
    length: Optional[str] = Field(default="medium", description="short | medium | long")


@router.post("/analyze", summary="تحليل شامل للنص")
async def analyze(body: TextInput):
    """
    تحليل شامل للنص العربي أو الإنجليزي يشمل:
    - ملخص تلقائي
    - تحليل المشاعر
    - استخراج الكلمات المفتاحية
    - استخراج الكيانات (أسماء، أماكن، منظمات، تواريخ)
    - اكتشاف اللغة
    """
    try:
        result = await analyze_text(body.text)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/summarize", summary="تلخيص النص")
async def summarize(body: SummarizeInput):
    """
    تلخيص النص بأحجام مختلفة:
    - short: جملة واحدة
    - medium: 2-3 جمل (افتراضي)
    - long: فقرة كاملة
    """
    try:
        result = await summarize_text(body.text, body.length)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/entities", summary="استخراج الكيانات المسماة")
async def entities(body: TextInput):
    """
    استخراج الكيانات المسماة من النص:
    - أشخاص، منظمات، أماكن، تواريخ، أرقام
    """
    try:
        result = await extract_entities(body.text)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))