# Fitness-Health-Data-Visualization
Fitness and Health Data Visualization
A Python data analysis and visualization prototype built for the B.Tech (CSE - Cyber Security) academic project at Geethanjali College of Engineering and Technology (2026-2027).

## Team:

P. NITYA (25R11A6247), R. OLIVE RAMOLA (25R11A6251)

Guide: Ms. G. Sri Lavanya, Assistant Professor

LIVE PROTOTYPE: https://fitness-health-data-visualization-kqbld69b3hvde3vnqjs5zg.streamlit.app/

## Features
Creates and processes a 20-day synthetic wellness dataset (2026-01-01 to 2026-01-20)

Computes derived Day and Week fields, summary averages, and weekly step groupings using Pandas

Exports the cleaned dataset to fitness_health_dataset.csv

Generates 7 charts: Daily Step Count, Daily Sleep Duration, Daily Calories Burned, Daily Workout Duration, Fitness Data Correlation Matrix (Heatmap), Average Steps by Week, and Workout Duration vs Calories Burned

Interactive Streamlit prototype (app.py) displaying KPI metrics, full dataset table, and all 7 visualizations

## Run Locally

python -m venv .venv
 Windows PowerShell: .venv\Scripts\Activate.ps1

 
 Windows CMD:        .venv\Scripts\activate.bat

 
 macOS / Linux:      source .venv/bin/activate
 

pip install -r requirements.txt

 Option A: Generate CSV and display 7 Matplotlib charts
 
python fitness_health.py

 Option B: Launch interactive dashboard prototype
 
streamlit run app.py
