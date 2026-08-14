import os
import glob
from google import genai
from google.genai import types
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

class ImageMetadata(BaseModel):
    subject: str = Field(description="Primary focal point of the image (e.g., lion)")
    category: str = Field(description="Broad category (e.g., animal)")
    attributes: list[str] = Field(description="Visual details or setting cues")
    caption: str = Field(description="Descriptive summary for embedding generation")
    confidence: float = Field(description="Model certainty score between 0 and 1", ge=0.0, le=1.0)

def analyze_and_embed_image(image_path: str) -> dict:
    mime_type = "image/png" if image_path.endswith(".png") else "image/jpeg"
    with open(image_path, "rb") as f:
        image_bytes = f.read()

    # 1. Vision Analysis with Gemini Flash
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=[
            types.Part.from_bytes(data=image_bytes, mime_type=mime_type),
            "Analyze this image and return structured metadata matching the schema."
        ],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=ImageMetadata,
        ),
    )
    
    metadata: ImageMetadata = response.parsed
    
    # Track Token Usage / Cost Estimation (Requirement)
    usage = response.usage_metadata
    tokens_used = usage.total_token_count if usage else 0
    estimated_cost = tokens_used * 0.000001 # Placeholder calculation per token

    # 2. Generate Embedding for Semantic Matching / Mismatch Guard
    embedding_response = client.models.embed_content(
        model="text-embedding-004",
        contents=metadata.caption,
    )
    embedding = embedding_response.embeddings[0].values

    # 3. Mismatch Guard Logic
    CONFIDENCE_THRESHOLD = 0.75
    status = "approved" if metadata.confidence >= CONFIDENCE_THRESHOLD else "flagged_for_review"

    return {
        "file": image_path,
        "status": status,
        "metadata": metadata.model_dump(),
        "embedding_vector_length": len(embedding),
        "token_usage": tokens_used,
        "estimated_cost_usd": estimated_cost
    }