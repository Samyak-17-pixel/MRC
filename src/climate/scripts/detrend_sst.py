import pandas as pd
from scipy.signal import detrend

from pathlib import Path
REPO_ROOT = Path(__file__).resolve().parents[3]

for region in [
    "north",
    "central",
    "south"
]:

    df = pd.read_csv(
        f"{REPO_ROOT}/outputs/timeseries/{region}_bob_sst.csv"
    )

    df["SST_detrended"] = detrend(df["SST"])

    df.to_csv(
        f"{REPO_ROOT}/outputs/timeseries/{region}_bob_sst_detrended.csv",
        index=False
    )

print("Detrending complete")
