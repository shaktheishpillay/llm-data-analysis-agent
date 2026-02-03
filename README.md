📊 LLM Data Analysis Agent

An end-to-end LLM-powered analytics application that allows users to upload a CSV dataset and ask natural-language questions.
The system automatically inspects the schema, generates SQL, executes queries, and visualizes results — all without the user writing code.

Built as a production-style system using FastAPI, DuckDB, LangChain, Streamlit, and Docker.

🚀 Features

📁 Upload CSV datasets dynamically

🧠 Ask questions in plain English

🧾 Automatic schema inspection (no hallucinated columns)

🧮 LLM-generated SQL (shown to the user)

📊 Auto-generated visualizations for aggregations

🔁 Case-insensitive querying (robust to user input)

🐳 Fully containerized with Docker Compose

🧱 Clean API + UI separation

🧠 How It Works (High Level)

User uploads a CSV file

Dataset is loaded into DuckDB

LLM inspects the table schema

LLM generates SQL following strict rules

SQL is executed safely

Results are:

explained in natural language

returned as tables (if applicable)

visualized automatically in the UI

🏗️ Architecture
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

🧪 Example Questions

Total sales by country

Total amount by product

What is the total amount for Mint Chip Choco sales in the UK?

Top 5 products by revenue

Sales distribution across regions

Charts are rendered automatically when the result is tabular.

🛠️ Tech Stack

Frontend: Streamlit

Backend: FastAPI

LLM Orchestration: LangChain

Database: DuckDB

LLM: OpenAI (GPT-4o-mini)

Containerization: Docker & Docker Compose

🐳 Running with Docker (Recommended)
Prerequisites

Docker

Docker Compose

Start the app
docker compose up --build

Access

UI: http://localhost:8501

API Docs: http://localhost:8000/docs

🧑‍💻 Local Development (Optional)
python -m venv daa-env
source daa-env/bin/activate
pip install -r requirements.txt


Run API:

uvicorn api.main:app --reload


Run UI:

streamlit run ui/app.py

🔐 Environment Variables

Create a .env file in the root:

OPENAI_API_KEY=your_api_key_here


.env is excluded from version control.

📌 Design Decisions

DuckDB for fast, in-process analytics

Schema-first prompting to avoid SQL hallucinations

Strict agent rules to prevent incorrect aggregations

Backend-driven charts (no LLM formatting)

Docker-first setup for reproducibility

📈 Future Improvements

User authentication

Dataset profiling summaries

Saved query history

Multi-dataset support

Cloud deployment (AWS / GCP)


👤 Author

Shaktheish Pillay
LLM / Data / Backend Engineering
