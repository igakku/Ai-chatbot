Backend (FastAPI) for AI Data Agent

How to run:
1. python -m venv .venv
2. source .venv/bin/activate   (or .venv\Scripts\activate on Windows)
3. pip install -r app/requirements.txt
4. set OPENAI_API_KEY if you want LLM-based SQL generation
5. uvicorn app.main:app --reload --port 8000
