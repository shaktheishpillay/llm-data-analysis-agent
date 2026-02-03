import duckdb
import os

# Persistent DuckDB database
DB_PATH = "data/sales.duckdb"

# Currently active CSV
CURRENT_CSV_PATH = "data/sample.csv"


def set_csv_path(path: str):
    """
    Called when a new CSV is uploaded.
    Reloads the DuckDB table.
    """
    global CURRENT_CSV_PATH
    CURRENT_CSV_PATH = path
    _reload_table()


def _get_connection():
    os.makedirs("data", exist_ok=True)
    return duckdb.connect(DB_PATH)


def _reload_table():
    """
    Load CSV into DuckDB once.
    """
    con = _get_connection()

    con.execute("DROP TABLE IF EXISTS sales")

    con.execute(f"""
        CREATE TABLE sales AS
        SELECT
            *,
            CAST(
                REPLACE(REPLACE(Amount, '$', ''), ',', '')
                AS DOUBLE
            ) AS Amount_numeric,
            LOWER(Product) AS product_lc,
            LOWER(Country) AS country_lc
        FROM read_csv_auto('{CURRENT_CSV_PATH}')
    """)

    con.close()


def describe_table() -> str:
    """
    Return schema for LLM.
    """
    con = _get_connection()
    df = con.execute("DESCRIBE sales").fetchdf()
    con.close()
    return df.to_string(index=False)


def run_sql(query: str) -> str:
    """
    Execute SQL safely.
    Auto-fix common LLM mistakes.
    """

    if not query:
        raise ValueError("Empty SQL query")

    query = query.strip()

    # Remove markdown fences
    if query.startswith("```"):
        query = query.replace("```sql", "").replace("```", "").strip()

    # Remove wrapping quotes
    if (
        (query.startswith('"') and query.endswith('"')) or
        (query.startswith("'") and query.endswith("'"))
    ):
        query = query[1:-1].strip()

    # 🔒 CRITICAL FIX:
    # If LLM uses SUM(amount), force Amount_numeric
    lowered = query.lower()
    if "sum(amount)" in lowered:
        query = query.replace("SUM(amount)", "SUM(Amount_numeric)")
        query = query.replace("sum(amount)", "SUM(Amount_numeric)")

    con = _get_connection()
    df = con.execute(query).fetchdf()
    con.close()

    return df.to_string(index=False)

