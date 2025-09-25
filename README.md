AI Data Agent - Full Project

This project contains:
- backend: FastAPI + DuckDB + optional OpenAI LLM integration
- frontend: Vite + React minimal UI

Steps to run locally:

1. Backend
   - cd backend
   - python -m venv .venv
   - source .venv/bin/activate   (Windows: .venv\Scripts\activate)
   - pip install -r app/requirements.txt
   - uvicorn app.main:app --reload --port 8000

2. Frontend
   - cd frontend
   - npm install
   - npm run dev

Use the frontend to call the backend at /api/ask (ensure proxy or CORS config).
