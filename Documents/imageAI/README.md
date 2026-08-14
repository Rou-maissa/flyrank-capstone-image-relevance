# NovaBiomass AI Vision Pipeline & Mismatch Guard

A robust backend AI engineering capstone project designed for automated image relevance checking, structured metadata extraction, semantic embedding generation, and proactive mismatch guarding using the Google GenAI SDK and FastAPI.

---

## Features
- **Structured Vision Analysis**: Utilizes `gemini-2.5-flash` combined with Pydantic schemas to extract strict JSON metadata (`subject`, `category`, `attributes`, `caption`, `confidence`).
- **Mismatch Guard**: Automatically evaluates model confidence scores against a defined threshold (0.75) to flag or approve images.
- **Semantic Embeddings**: Generates vectors using `text-embedding-004` for semantic matching.
- **FastAPI Service**: Provides clean, programmatic endpoints for integration.
- **Cost & Token Tracking**: Logs token consumption per API request for operational visibility.

---

## Project Structure
```
imageAI/
│
├── datasets/            # Image corpus storage
├── pipeline.py          # Core vision pipeline, embeddings, and mismatch guard logic
├── main.py              # FastAPI application server
├── capstone.yaml        # Project configuration and metadata spec
├── BUILDLOG.md          # Development history and engineering milestones
├── EVIDENCE.md          # Testing proofs and verification logs
├── requirements.txt     # Python dependencies
└── .env                 # Environment variables (API keys) 
```
## Project Structure
Clone the repository and navigate to the project folder:

Bash
cd C:\Users\pc\Documents\imageAI
Create and activate a virtual environment:

Bash
python -m venv venv
.venv\Scripts\Activate.ps1
Install dependencies:

Bash
pip install google-genai pydantic python-dotenv fastapi uvicorn
Configure your environment variables:
Create a .env file in the root directory and add your Gemini API key:

Extrait de code
GEMINI_API_KEY=your_actual_api_key_here
Running the Application
Start the FastAPI server using Uvicorn:

Bash
uvicorn main:app --reload
Access the interactive API documentation (Swagger UI) at: http://127.0.0.1:8000/docs

Check service health at: http://127.0.0.1:8000/health
