from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pipeline import analyze_and_embed_image

app = FastAPI(title="FlyRank Image Relevance & Mismatch Guard API")

class ImageProcessRequest(BaseModel):
    file_path: str

@app.post("/api/v1/analyze")
def analyze_endpoint(payload: ImageProcessRequest):
    try:
        result = analyze_and_embed_image(payload.file_path)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "healthy"}