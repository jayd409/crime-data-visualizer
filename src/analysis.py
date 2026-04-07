import pandas as pd
import numpy as np

def by_crime_type(df):
    g = df.groupby('crime_type').agg(
        count=('incident_id', 'count'),
        resolve_rate=('resolved', 'mean'),
        avg_response=('response_mins', 'mean')
    ).reset_index()
    return g.sort_values('count', ascending=False)

def by_district(df):
    g = df.groupby('district').agg(
        count=('incident_id', 'count'),
        resolve_rate=('resolved', 'mean')
    ).reset_index().sort_values('count', ascending=False)
    return g

def monthly_trend(df):
    pivot = df.pivot_table(
        values='incident_id',
        index='month',
        columns='year',
        aggfunc='count',
        fill_value=0
    )
    return pivot

def hourly_pivot(df):
    pivot = df.pivot_table(
        values='incident_id',
        index='hour',
        columns='crime_type',
        aggfunc='count',
        fill_value=0
    )
    return pivot

def yoy_change(df):
    yearly = df.groupby(['year', 'crime_type']).size().unstack(fill_value=0)
    pct_change = yearly.pct_change() * 100
    return pct_change.iloc[1:].round(1)

def hotspot_score(df):
    """Z-score based district risk scoring."""
    d = df.groupby('district').agg(
        count=('incident_id', 'count'),
        resolve_rate=('resolved', 'mean')
    ).reset_index()

    d['count_z'] = (d['count'] - d['count'].mean()) / d['count'].std()
    d['resolve_z'] = (d['resolve_rate'] - d['resolve_rate'].mean()) / d['resolve_rate'].std()
    d['hotspot_score'] = (d['count_z'] - d['resolve_z']).round(3)
    d['risk_tier'] = pd.cut(d['hotspot_score'], bins=[-99, -0.5, 0.5, 99],
                            labels=['Low', 'Medium', 'High'])
    return d.sort_values('hotspot_score', ascending=False)
