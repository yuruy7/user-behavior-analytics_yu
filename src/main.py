import argparse
import os
import pandas as pd

from clean_events import clean_events
from compute_dau import compute_dau
from validate_results import validate

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    df = pd.read_csv(args.input, dtype=str)
    clean_df, abnormal_df = clean_events(df)

    dau_df = compute_dau(clean_df)
    validate(dau_df, clean_df)

    dau_df.to_csv(os.path.join(args.output, "dau_report.csv"), index=False)
    abnormal_df.to_csv(os.path.join(args.output, "abnormal_events.csv"), index=False)

    print("DAU report:")
    print(dau_df.to_string(index=False))
    print(f"abnormal records: {len(abnormal_df)}")

if __name__ == "__main__":
    main()