from dotenv import load_dotenv
load_dotenv()

from agent.agent import run_agent

if __name__ == "__main__":
    question = "What is the total revenue by region?"
    answer = run_agent(question)
    print("\nFINAL ANSWER:\n")
    print(answer)
