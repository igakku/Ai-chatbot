from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from pydantic import BaseModel
from app.llm import LLM
from app.db import Database
from app.executor import Executor
import os
import shutil

app = FastAPI(title="AI Data Agent")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")  # set this in env to enable LLM features

llm = LLM(api_key=OPENAI_API_KEY)
db = Database(str(Path:=os.path.join(os.getcwd(), "data", "agent.duckdb")))
execu = Executor(db=db, llm=llm)

class AskRequest(BaseModel):
    question: str

@app.post('/api/ask')
async def ask(req: AskRequest):
    q = req.question
    try:
        response = execu.handle_question(q)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post('/api/upload-csv')
async def upload_csv(file: UploadFile = File(...), table_name: str = Form("uploaded")):
    # Save uploaded file temporarily
    tmp_dir = os.path.join(os.getcwd(), "data", "uploads")
    os.makedirs(tmp_dir, exist_ok=True)
    tmp_path = os.path.join(tmp_dir, file.filename)
    with open(tmp_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    # ingest into DuckDB
    try:
        db.ingest_csv(tmp_path, table_name)
        return {"status": "ok", "table": table_name}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
