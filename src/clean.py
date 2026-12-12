import sys
from common import load_raw, clean

if __name__ == "__main__":
    raw = load_raw(sys.argv[1])
    df = clean(raw)
    print(f"rows: raw={len(raw)}, after cleaning={len(df)}")
    df.to_csv(sys.argv[2], index=False)
