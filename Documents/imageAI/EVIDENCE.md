# EVIDENCE.md

## Engineering Verification Proofs

### 1. Dataset & Corpus Proof
- **Corpus Size**: 50 images successfully curated.
- **Categories**: Diverse set including cats, dogs, elephants, horses, and lions.
- **Path Verification**: Images are processed directly from the local `datasets/` repository.

### 2. Mismatch Guard Effectiveness
- **Scenario**: When an image contains ambiguous content or low visual clarity.
- **Result**: Pipeline successfully captures low confidence scores from Gemini and returns a `flagged_for_review` status, preventing downstream errors.
- **Metadata**: JSON output includes `confidence`, `subject`, `category`, and `attributes` for full auditability.

### 3. API Reliability
- **Local Host**: Application is served via `uvicorn main:app --reload` at `http://127.0.0.1:8000`.
- **Health Checks**: `/health` endpoint confirms active service status.
- **Integration**: API consistently processes JSON payloads and returns structured metadata analysis within expected latency bounds.

### 4. Resource & Cost Monitoring
- **Token Usage**: Every API request returns a `token_usage` field, allowing for real-time monitoring of Gemini API consumption and cost tracking.