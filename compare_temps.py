import xarray as xr

ds_feb = xr.open_dataset('data/era5_temp_20260222.nc', engine='netcdf4')
ds_jan = xr.open_dataset('data/era5_temp_test.nc', engine='netcdf4')

temp_feb = (ds_feb.t2m - 273.15).mean()
temp_jan = (ds_jan.t2m - 273.15).mean()

print(f'Jan 2024 avg: {float(temp_jan):.1f}C')
print(f'Feb 2026 avg: {float(temp_feb):.1f}C')
print(f'Difference: {float(temp_feb - temp_jan):.1f}C')
