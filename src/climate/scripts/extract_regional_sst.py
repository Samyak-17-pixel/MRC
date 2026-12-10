import xarray as xr
import pandas as pd

from pathlib import Path
REPO_ROOT = Path(__file__).resolve().parents[3]

file = str(REPO_ROOT) + "/outputs/timeseries/combined_sst_2006_2025.nc"

ds = xr.open_dataset(file)

sst = ds["thetao"].isel(depth=0)

north = sst.sel(
    latitude=slice(15,22),
    longitude=slice(85,95)
)

central = sst.sel(
    latitude=slice(10,15),
    longitude=slice(85,95)
)

south = sst.sel(
    latitude=slice(5,10),
    longitude=slice(85,95)
)

north_ts = north.mean(dim=["latitude","longitude"])
central_ts = central.mean(dim=["latitude","longitude"])
south_ts = south.mean(dim=["latitude","longitude"])

pd.DataFrame({
    "Date": north_ts.time.values,
    "SST": north_ts.values
}).to_csv(
    str(REPO_ROOT) + "/outputs/timeseries/north_bob_sst.csv",
    index=False
)

pd.DataFrame({
    "Date": central_ts.time.values,
    "SST": central_ts.values
}).to_csv(
    str(REPO_ROOT) + "/outputs/timeseries/central_bob_sst.csv",
    index=False
)

pd.DataFrame({
    "Date": south_ts.time.values,
    "SST": south_ts.values
}).to_csv(
    str(REPO_ROOT) + "/outputs/timeseries/south_bob_sst.csv",
    index=False
)

print("Done")
