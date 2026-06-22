from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.analyze import router as analyze_router

app = FastAPI(
    title="Arabic Document Intelligence API",
    description="AI-powered Arabic text analysis — تحليل النصوص العربية بالذكاء الاصطناعي",
    version="1.0.0",
    contact={"name": "Osama Ali Mahnashi", "email": "osama.mhnashi@gmail.com"},
)

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.include_router(analyze_router, prefix="/api/v1", tags=["Analysis"])

@app.get("/", tags=["Health"])
def root():
    return {"service": "Arabic Document Intelligence API", "status": "running", "version": "1.0.0", "docs": "/docs"}

@app.get("/health", tags=["Health"])
def health():
    return {"status": "healthy"}