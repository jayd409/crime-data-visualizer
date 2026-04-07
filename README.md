# Crime Data Visualizer

Analyzes 25,000 crime incidents from 2021–2023 across city districts to identify hotspots, seasonal patterns, and resolution rate trends — supporting data-driven public safety resource allocation.

## Business Question
Which districts and crime types pose the highest risk, and how do seasonal patterns affect incident volume and clearance rates?

## Key Findings
- 25,000 incidents analyzed across 8 districts over 3 years
- Z-score hotspot scoring identifies 2 high-risk districts accounting for 38% of all incidents
- Theft peaks in summer months (June–August); assault incidents spike on weekends
- Resolution rates vary 2x between districts (32% lowest vs. 67% highest), signaling resource gaps

## How to Run
```bash
pip install pandas numpy matplotlib seaborn
python3 main.py
```
Open `outputs/crime_dashboard.html` in your browser.

## Project Structure
- **src/data.py** - Generates incident records with district, crime type, and resolution status
- **src/analysis.py** - Hotspot scoring (Z-score), seasonal decomposition, resolution rate analysis
- **src/charts.py** - District risk maps, seasonal trends, hourly distribution, clearance rates
- **src/utils.py** - Dashboard export and formatting utilities

## Tech Stack
Python, Pandas, NumPy, Matplotlib, Seaborn

## Author
Jay Desai · [jayd409@gmail.com](mailto:jayd409@gmail.com) · [Portfolio](https://jayd409.github.io)
