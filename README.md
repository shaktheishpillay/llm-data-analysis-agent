# 📊 LLM Data Analysis Agent

An end-to-end **LLM-powered analytics application** that allows users to upload a CSV dataset and ask natural-language questions.  
The system automatically inspects the schema, generates SQL, executes queries, and visualizes results — without the user writing any SQL.

Built as a **production-style system** using FastAPI, DuckDB, LangChain, Streamlit, and Docker.

---

## 🚀 Features

- 📁 Upload CSV datasets dynamically
- 🧠 Ask questions in plain English
- 🧾 Automatic schema inspection (prevents column hallucination)
- 🧮 LLM-generated SQL (fully transparent to the user)
- 📊 Auto-generated charts for aggregations
- 🔁 Case-insensitive querying (robust to user input)
- 🐳 Fully containerized using Docker Compose
- 🧱 Clean API + UI separation

---

## 🧠 How It Works

1. User uploads a CSV file  
2. Dataset is loaded into DuckDB  
3. LLM inspects the table schema  
4. LLM generates SQL following strict rules  
5. SQL is executed safely  
6. Results are:
   - explained in natural language
   - returned as tables when applicable
   - visualized automatically in the UI

---

## 🏗️ System Architecture

```
┌────────────┐      ┌────────────┐      ┌────────────┐
│  Streamlit │ ---> │  FastAPI   │ ---> │  DuckDB    │
│    (UI)    │      │   (API)    │      │ (Analytics)│
└────────────┘      └────────────┘      └────────────┘
                          │
                          ▼
                    ┌──────────┐
                    │   LLM    │
                    │ (OpenAI) │
                    └──────────┘
```

---

## 🧪 Example Questions

- Total sales by country  
- Total amount by product  
- What is the total amount for Mint Chip Choco sales in the UK?  
- Top 5 products by revenue  
- Sales distribution across regions  

Charts appear automatically when results are tabular.

---

## 🛠️ Tech Stack

- Frontend: Streamlit  
- Backend: FastAPI  
- LLM Orchestration: LangChain  
- Database: DuckDB  
- LLM: OpenAI (GPT-4o-mini)  
- Containerization: Docker & Docker Compose  

---

## 🐳 Run with Docker (Recommended)

### Prerequisites
- Docker
- Docker Compose

### Start the app
```bash
docker compose up --build
```

### Access
- UI: http://localhost:8501  
- API Docs: http://localhost:8000/docs  

---

## 🧑‍💻 Local Development

```bash
python -m venv daa-env
source daa-env/bin/activate
pip install -r requirements.txt
```

Run API:
```bash
uvicorn api.main:app --reload
```

Run UI:
```bash
streamlit run ui/app.py
```

---

## 🔐 Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key_here
```

The `.env` file is excluded from version control.

---

## 📌 Design Decisions

- DuckDB for fast in-process analytics
- Schema-first prompting to prevent SQL hallucination
- Strict agent rules to enforce correct numeric aggregation
- Backend-driven visualization (no LLM chart formatting)
- Docker-first setup for reproducibility

---

## 📈 Future Improvements

- User authentication
- Dataset profiling summaries
- Saved query history
- Multi-dataset support
- Cloud deployment (AWS / GCP)

---

## 👤 Author

Shaktheish Pillay
LLM / Data / Backend Engineering
