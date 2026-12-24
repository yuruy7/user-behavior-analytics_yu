import pandas as pd

def validate(dau_df: pd.DataFrame, clean_df: pd.DataFrame):
    # 独立校验：用集合计算
    expected = (
        clean_df.assign(d=clean_df["event_time_parsed"].dt.date)
        .groupby("d")["user_id"]
        .apply(lambda s: len(set(s)))
        .reset_index()
        .rename(columns={"d": "event_date", "user_id": "dau"})
    )
    merged = dau_df.merge(expected, on="event_date", suffixes=("_calc", "_exp"))
    assert (merged["dau_calc"] == merged["dau_exp"]).all(), "DAU mismatch"
    assert (merged["dau_calc"] <= len(clean_df)).all(), "DAU > events"
    return True