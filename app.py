import streamlit as st
import requests
import pandas as pd
from io import StringIO
import altair as alt

API_URL = "http://api:8000"


# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="LLM Data Analysis Agent",
    page_icon="📊",
    layout="wide"
)


# ---------- SESSION STATE ----------
if "history" not in st.session_state:
    st.session_state.history = []


# ---------- SIDEBAR ----------
st.sidebar.title("📁 Dataset")
st.sidebar.markdown("Upload a CSV file to analyze using natural language.")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV",
    type=["csv"]
)

st.sidebar.divider()

# ---------- QUERY HISTORY ----------
if st.session_state.history:
    st.sidebar.markdown("### 🕘 Recent Questions")
    for item in reversed(st.session_state.history[-5:]):
        st.sidebar.markdown(f"- {item['question']}")


# ---------- MAIN TITLE ----------
st.title("📊 LLM-Powered Data Analysis Agent")
st.caption(
    "Ask questions in plain English. The agent inspects schema, generates SQL, "
    "executes queries, and explains the results."
)


# ---------- FILE UPLOAD ----------
if uploaded_file:
    with st.spinner("Uploading dataset..."):
        try:
            response = requests.post(
                f"{API_URL}/upload-csv",
                files={"file": uploaded_file}
            )
            response.raise_for_status()
            st.sidebar.success("Dataset uploaded successfully ✅")
        except Exception:
            st.sidebar.error("Failed to upload dataset ❌")


st.divider()


# ---------- QUESTION INPUT ----------
st.subheader("💬 Ask a question")

question = st.text_input(
    "Example: What is the total amount for Mint Chip Choco sales in the UK?"
)


# ---------- RUN QUERY ----------
if st.button("Analyze", use_container_width=True):

    if not uploaded_file:
        st.warning("Please upload a dataset first.")
        st.stop()

    if not question:
        st.warning("Please enter a question.")
        st.stop()

    with st.spinner("Analyzing with LLM agent..."):
        try:
            # 🔑 IMPORTANT: use analyze-with-table
            response = requests.post(
                f"{API_URL}/analyze-with-table",
                json={"question": question}
            )
            response.raise_for_status()
            result = response.json()
        except Exception:
            st.error("Something went wrong. Try rephrasing the question.")
            st.stop()

    # ---------- STORE HISTORY ----------
    st.session_state.history.append({
        "question": question,
        "answer": result.get("answer"),
        "sql": result.get("sql")
    })

    # ---------- ANSWER ----------
    st.success("Analysis complete ✅")

    st.markdown("## 🧠 Answer")
    st.markdown(result["answer"])

    # ---------- GENERATED SQL ----------
    if result.get("sql"):
        with st.expander("🧾 View generated SQL"):
            st.code(result["sql"], language="sql")

     # ---------- VISUALIZATION (BULLETPROOF) ----------
    if result.get("table"):
        try:
            import matplotlib.pyplot as plt

            df = pd.read_csv(StringIO(result["table"]))

            # 🔥 Drop accidental index column
            if df.columns[0].lower().startswith("unnamed"):
                df = df.iloc[:, 1:]

            st.markdown("## 📊 Visualization")

            # Ensure numeric columns are numeric
            for col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="ignore")

            # ---- CASE 1: single value (1x1)
            if df.shape == (1, 1):
                st.metric(
                    label=df.columns[0],
                    value=f"{df.iloc[0, 0]:,.2f}"
                )

            # ---- CASE 2: one numeric column (Nx1)
            elif df.shape[1] == 1:
                fig, ax = plt.subplots(figsize=(8, 4))
                ax.bar(df.index.astype(str), df.iloc[:, 0])

                ax.set_ylabel(df.columns[0])
                ax.set_title("Aggregated Results")

                st.pyplot(fig)

            # ---- CASE 3: category + value (Nx2) ✅
            elif df.shape[1] == 2:
                fig, ax = plt.subplots(figsize=(8, 4))
                ax.bar(df.iloc[:, 0], df.iloc[:, 1])

                ax.set_xlabel(df.columns[0])
                ax.set_ylabel(df.columns[1])
                ax.set_title("Aggregated Results")

                plt.xticks(rotation=45, ha="right")
                st.pyplot(fig)

            # ---- FALLBACK
            else:
                st.dataframe(df, use_container_width=True)

        except Exception as e:
            st.error(f"Visualization error: {e}")



# ---------- FOOTER ----------
st.divider()
st.caption("Built with FastAPI, LangChain, DuckDB, and Streamlit")
