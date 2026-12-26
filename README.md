# AI Medical Assistant: RAG-Based Clinical Q&A

Answers from documents in `data/`, cites sources, refuses when evidence is weak and flags emergency keywords. **Educational use only.** The sample knowledge base is not clinically validated.

Flow: sentence chunking → MiniLM embeddings → FAISS → optional cross-encoder → evidence threshold → Claude or extractive answer.

## Run on Windows (PowerShell, Python 3.11)

    py -3.11 -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements-api.txt
    $env:ENABLE_LOCAL_LLM="0"
    uvicorn api:app --reload        # http://127.0.0.1:8000/docs
    streamlit run app.py            # UI
    python evaluate.py              # writes results.md and results.csv

## API

`GET /health`, `POST /ask`

    Invoke-RestMethod http://127.0.0.1:8000/ask -Method Post -ContentType "application/json" -Body '{"question":"How is dengue spread?"}'

| Variable | Purpose | Default |
|---|---|---|
| ANTHROPIC_API_KEY | Claude answers (paid); otherwise extractive | unset |
| CLAUDE_MODEL | Claude model ID | claude-sonnet-5-6 |
| SERVICE_API_KEY | Require `X-API-Key` header on /ask | unset |
| MIN_SIM | Evidence threshold | 0.30 |
| USE_RERANKER | 1 to enable | 0 |
| ENABLE_LOCAL_LLM | Local Flan-T5 | 1 (0 in Docker) |

## Tests

    pip install -r requirements-dev.txt
    pytest -q

## Deploy

    docker build -t medical-rag .
    docker run -p 8000:7860 medical-rag

On a host that builds from a Dockerfile (e.g. Render, Railway, Hugging Face Docker Spaces): push this folder to GitHub, create a Docker web service from it, set the health check to `/health`, and add any variables above as secrets. Allow about 1 GB RAM or more (estimate); 512 MB plans will likely run out of memory. Check each host's current pricing. If you set ANTHROPIC_API_KEY on a public URL, also set SERVICE_API_KEY.
