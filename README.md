# EAPS 507 Final Project: February 2021 Cold Air Outbreak
# Project Overview 
This repo contains a final project that looks into the atmospheric conditions connected with the February 2021 cold air outbreak in the central US. The main objective of this project was to look into the large scale atmospheric circulation patterns and upper level conditions connected to changes in surface temperature that occurred on February 2021. This project used data from ERA5 reanalysis data from the European Centre for Medium Range Weather Forecasts (ECMWF) to dive deep into the near surface temperatures, geopotential heights and upper level winds. 
# Research Question 
How did upper level atmospheric circulation and 500 hPa geopotential height patterns relate to the February 2021 cold air outbreak across the central US?
# Data
In this project that data comes from ERA5 reanalysis data through the Copernicus Climate Data Store.

Time period: February 1–28, 2021
Geographic coverage: 25°N–55°N and 110°W–75°W
Temporal resolution: Hourly

These variables were analyzed throughout this project:

250 hPa U and V wind components: Used to calculate wind speed and examine jet stream patterns.
500 hPa geopotential: Converted to geopotential height to examine upper-level troughs and ridges.
2-meter temperature: Converted from Kelvin to Celsius to examine the evolution of surface temperatures.
The raw ERA5 data files are found in the data folder in the folder that says raw.

# Methods 
During this project I used multiple different packages like Numpy, Pandas, Xarray, Matplotlib and Python. 
The main data analysis is calculating 250 hPa wind speed from the U and V components, turning 500 hPa geopotential into geopotential height, changing the 2M temperature from Kelvin to Celsius, calculating the daily area weighted averages to highlight changes throughout the month of February, showing the differences between February 15th and February 23rd which were the coldest and warmest days of the month upon the calculations of area weighted daily mean temperature across the area of interest and finally representing my findings with figures to show the differences of structures of their respective surface temperatures, geopotential heights and upper level circulation. 

# Repo Structure 
EAPS-507-Final-Project/
├── data/
│   ├── README.md
│   └── raw/
├── figures/
├── notebooks/
│   └── final_analysis.ipynb
├── src/
│   └── analysis_tools.py
├── tests/
│   └── test_analysis_tools.py
├── environment.yml
├── README.md

# Environmental Setup
This project uses a Conda environment specified in the enviroment.yml
Create with this:
conda env create -f environment.yml
Then activate:
conda activate eaps507-final-project

# Run the Analysis
1) Get the ERA5 data files using the intstructions in the data/README.md
2) Place the files in the data/raw
3) Open the notebooks/final_analysis.ipynb
4) Run the notebook from start to finish

# Tests
Resusable analysis functions are in the src/analtysis_tools.py
Function tests are in the tests/test_analysis_tools.py. Run these tests in the terminal using: 
python -m pytest -q

# Limatations 
This data analysis project only focuses on one month of atmospheric conditions and looks at only the selected dates in February of 2021. It does not look at any long term climatological events/timelines. This project is only a analysis of atmospheric conditions during the certain period of February 1 - 28 2021.
