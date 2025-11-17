import pandas as pd
import os

def ingest_csv(path: str):
    """Simple ingestion function that reads a CSV and returns a DataFrame."""
    return pd.read_csv(path)

def save_pickle(df, path: str):
    df.to_pickle(path)
