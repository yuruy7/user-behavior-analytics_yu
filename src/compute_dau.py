import pandas as pd

def compute_dau(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("event_date", as_index=False)["user_id"]
        .nunique()
        .rename(columns={"user_id": "dau"})
    )