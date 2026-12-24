import pandas as pd
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from clean_events import clean_events

def test_empty_user_and_bad_time():
    df = pd.DataFrame({
        "event_id": ["e1", "e2", "e3"],
        "user_id": ["u1", "", "u2"],
        "event_time": ["2026-10-12T08:00:00", "2026-10-12T09:00:00", "not-a-time"],
        "event_type": ["login", "click", "view"],
        "device_id": ["web", "web", "ios"],
    })
    clean_df, abnormal_df = clean_events(df)
    assert len(clean_df) == 1
    assert len(abnormal_df) == 2