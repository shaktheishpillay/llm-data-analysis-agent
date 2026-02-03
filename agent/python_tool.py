import pandas as pd

def dataset_summary() -> str:
    df = pd.read_csv("data/sample.csv")
    return df.describe(include="all").to_string()
