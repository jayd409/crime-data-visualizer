#!/usr/bin/env python3
import sys
sys.path.insert(0, 'src')

from data import generate_crime_data
from analysis import by_crime_type, hotspot_score
from charts import build_dashboard
from database import save_to_db, query

df = generate_crime_data()
print(f"Total incidents: {len(df):,}")

by_type = by_crime_type(df)
print(f"Most common crime: {by_type.iloc[0]['crime_type']}")

hotspots = hotspot_score(df)
print(f"Highest risk district: {hotspots.iloc[0]['district']} (score: {hotspots.iloc[0]['hotspot_score']})")

save_to_db(df, 'crimes')

print("\n--- SQL Analytics (SQLite) ---")
r1 = query("SELECT crime_type, COUNT(*) as incidents FROM crimes GROUP BY crime_type ORDER BY incidents DESC")
print("Crimes by Type:")
print(r1.to_string(index=False))
r2 = query("SELECT district, COUNT(*) as incidents FROM crimes GROUP BY district ORDER BY incidents DESC LIMIT 10")
print("\nTop Districts by Incident Count:")
print(r2.to_string(index=False))

build_dashboard(df)
print("Dashboard complete!")
