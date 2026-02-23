import pandas as pd
import os
import math

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
FILE_PATH = os.path.join(BASE_DIR, "data", "sales.csv")

def get_dashboard_metrics():
    df = pd.read_csv(FILE_PATH)

    # ✅ normalize columns
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # 🔥 remove empty / unnamed columns caused by extra commas
    df = df.loc[:, ~df.columns.str.contains("^unnamed", case=False)]

    response = {
        "total_rows": int(len(df)),
        "columns": df.columns.tolist(),
        "numeric_summary": {}
    }

    numeric_cols = df.select_dtypes(include="number").columns

    def safe(v):
        if pd.isna(v):
            return None
        return float(v)

    for col in numeric_cols:
        response["numeric_summary"][col] = {
            "sum": safe(df[col].sum()),
            "avg": safe(df[col].mean()),
            "max": safe(df[col].max()),
            "min": safe(df[col].min())
        }

    return response