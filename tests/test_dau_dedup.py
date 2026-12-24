import pandas as pd
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from compute_dau import compute_dau

def test_same_user_same_day_counts_once():
    df = pd.DataFrame({
        "user_id": ["u1", "u1"],
        "event_date": [pd.Timestamp("2026-10-12").date(), pd.Timestamp("2026-10-12").date()]
    })
    res = compute_dau(df)
    assert res.loc[0, "dau"] == 1
def test_user_across_days_counts_each_day():
    df = pd.DataFrame({
        "user_id": ["u1", "u1"],
        "event_date": [pd.Timestamp("2026-10-12").date(), pd.Timestamp("2026-10-13").date()]
    })
    res = compute_dau(df)
    assert len(res) == 2
    assert list(res["dau"]) == [1, 1]