from dotenv import load_dotenv
load_dotenv()

import os
import shutil
from typing import Optional
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel

from agent.agent import run_agent
from agent.sql_tool import set_csv_path

# --------------------
# App setup
# --------------------
app = FastAPI(
    title="LLM Data Analysis Agent",
    description="Analyze structured datasets using natural language",
    version="1.0.0"
)

# --------------------
# Request / Response Schemas
# --------------------
class QueryRequest(BaseModel):
    question: str


class QueryResponse(BaseModel):
    answer: str
    sql: Optional[str]



# --------------------
# Routes
# --------------------
@app.post("/upload-csv")
def upload_csv(file: UploadFile = File(...)):
    os.makedirs("uploads", exist_ok=True)
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # 🔑 Set active dataset for DuckDB
    set_csv_path(file_path)

    return {
        "message": "File uploaded successfully",
        "file_path": file_path
    }


@app.post("/analyze", response_model=QueryResponse)
def analyze_data(request: QueryRequest):
    result = run_agent(request.question)

    # 🔒 Defensive handling (agent may return str OR dict)
    if isinstance(result, dict):
        return {
            "answer": result.get("answer"),
            "sql": result.get("sql")
        }
    else:
        return {
            "answer": result,
            "sql": None
        }
from agent.sql_tool import run_sql


@app.post("/analyze-with-table")
def analyze_with_table(request: QueryRequest):
    result = run_agent(request.question)

    table = None

    # If agent produced SQL, re-run it to fetch raw table
    if isinstance(result, dict) and result.get("sql"):
        try:
            table = run_sql(result["sql"])
        except Exception:
            table = None

    return {
        "answer": result["answer"] if isinstance(result, dict) else result,
        "sql": result.get("sql") if isinstance(result, dict) else None,
        "table": table
    }

