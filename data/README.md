# ERA5 Data Instructions 
# Data Source 
The atmospheric data used throughout this project was obtain from the CDS (Copernicus Climate Data Store) using the ERA5 hourly reanalysis data. 
ERA5 is produced by the European Centre for Medium-Range Weather Forecasts (ECMWF)
Link to source: https://cds.climate.copernicus.eu/
# Study Period and Zone 
Start date: February 1st, 2021
End date: February 28th, 2021
Temporal Resolution: Hourly 
North Border: 55 N
South Border: 25 N
West Border: -110 W
Eastern Border: -75 W

# Datasets and Variables 
Two ERA5 datasets were downloaded from this site

# 1. Pressure Level Data
Dataset: ERA5 hourly data on pressure levels from 1940 to present
Variables: Geopotential (z), U component of wind (u) and V component of wind (v)
Pressure: 250 hPa and 500 hPa
Filename: ERA5pressureLevels.grib

# 2. Single Level Data
Dataset: ERA5 hourly data on single levels from 1940 to present.
Variable: 2 meter temperature (t2m)

# Data Processing 
The raw data were analyzed with Python and Xarray
Calculated 250 hPa wind speed with the U and V components, 500 hPa geopotential was turned into geopotential height using g = 9.81, 2 meter temperature was turned into Celsius from Kelvin and daily weighted averages were calculated from latitude based cosine formulas. 

# File Organization 
data/
└── raw/
    ├── ERA5pressureLevels.grib
    └── ERA5singleLevels.grib

# Regenerating Data Download
To redo this project go to the CDS and select the ERA5 hourly pressure level and single level datasets. Then using the variables listed above to fill out the information you need on the website you will be able to reproduce the exact same solutions and findings of this data analysis project. 
