import pandas as pd

COLS = ["cement", "slag", "fly_ash", "water", "superplasticizer",
        "coarse_agg", "fine_agg", "age", "strength"]


def load_raw(path):
    df = pd.read_csv(path, skipinitialspace=True)
    df.columns = COLS  # original column names are long; rename by position
    return df.apply(pd.to_numeric, errors="coerce")


def clean(df):
    df = df.dropna().drop_duplicates().reset_index(drop=True)
    df = df[(df.cement > 0) & (df.age > 0)].copy()
    df["wc"] = df["water"] / df["cement"]
    return df.reset_index(drop=True)
