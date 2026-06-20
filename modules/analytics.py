import pandas as pd

def calculate_metrics(df: pd.DataFrame) -> dict:
    if df.empty:
        return {
            "rows": 0,
            "cols": 0,
            "missing_values": 0,
            "numeric_cols": 0
        }
    
    return {
        "rows": df.shape[0],
        "cols": df.shape[1],
        "missing_values": df.isna().sum().sum(),
        "numeric_cols": len(df.select_dtypes(include="number").columns)
    }
