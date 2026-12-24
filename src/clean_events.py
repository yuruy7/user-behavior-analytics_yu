import pandas as pd

def clean_events(df: pd.DataFrame):
    abnormal = []

    # 空 user_id
    mask_empty = df["user_id"].isna() | (df["user_id"].astype(str).str.strip() == "")
    abnormal.append(df[mask_empty].assign(reason="empty_user_id"))
    df = df[~mask_empty].copy()

    # 解析时间
    df["event_time_parsed"] = pd.to_datetime(df["event_time"], errors="coerce")
    mask_bad_time = df["event_time_parsed"].isna()
    abnormal.append(df[mask_bad_time].assign(reason="invalid_time"))
    df = df[~mask_bad_time].copy()

    # 未来时间
    now = pd.Timestamp("2026-10-23 23:59:59")
    mask_future = df["event_time_parsed"] > now
    abnormal.append(df[mask_future].assign(reason="future_time"))
    df = df[~mask_future].copy()

    # 重复 event_id 保留首条
    dup_mask = df.duplicated(subset=["event_id"], keep="first")
    abnormal.append(df[dup_mask].assign(reason="duplicate_event_id"))
    df = df[~dup_mask].copy()

    df["event_date"] = df["event_time_parsed"].dt.date

    abnormal_df = pd.concat(abnormal, ignore_index=True) if abnormal else pd.DataFrame()
    return df, abnormal_df