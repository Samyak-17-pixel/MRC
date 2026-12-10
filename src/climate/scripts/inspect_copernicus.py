import xarray as xr

from pathlib import Path
REPO_ROOT = Path(__file__).resolve().parents[3]

file = str(REPO_ROOT) + "/data/raw/copernicus_daily_sst_data_2016_2025.nc"

ds = xr.open_dataset(file)

print(ds)

print("\nVariables:")
print(list(ds.data_vars))

print("\nCoordinates:")
print(list(ds.coords))

print("\nTime range:")
print(ds.time.min().values)
print(ds.time.max().values)
