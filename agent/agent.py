from langchain_openai import ChatOpenAI
from langchain.agents import Tool, initialize_agent
from agent.sql_tool import run_sql, describe_table

# 🔑 store last SQL generated
LAST_SQL = None


def run_agent(user_query: str) -> dict:
    """
    Run the LLM agent on a natural language query.
    Returns:
    - answer
    - generated SQL
    """
    global LAST_SQL

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    schema_tool = Tool(
        name="Dataset Schema Tool",
        func=lambda _: describe_table(),
        description=(
            "Returns the table schema. IMPORTANT RULES:\n"
            "- NEVER use the `Amount` column for calculations\n"
            "- ALWAYS use `Amount_numeric` for sums, averages, totals\n"
            "- Use `product_lc` and `country_lc` for case-insensitive filtering\n"
        )
    )

    def sql_tool_wrapper(query: str) -> str:
        global LAST_SQL
        LAST_SQL = query
        return run_sql(query)

    sql_tool = Tool(
        name="SQL Query Tool",
        func=sql_tool_wrapper,
        description=(
            "Execute SQL on the sales table.\n"
            "STRICT RULES:\n"
            "- Use Amount_numeric for ALL numeric calculations\n"
            "- NEVER use Amount\n"
            "- Prefer product_lc / country_lc for filters\n"
        )
    )

    agent = initialize_agent(
        tools=[schema_tool, sql_tool],
        llm=llm,
        agent="zero-shot-react-description",
        verbose=True
    )

    answer = agent.run(user_query)

    return {
        "answer": answer,
        "sql": LAST_SQL
    }
