import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from utils import save_html

def chart_yearly_trend(monthly_df):
    fig, ax = plt.subplots(figsize=(10, 5))
    for col in monthly_df.columns:
        ax.plot(monthly_df.index, monthly_df[col], marker='o', label=f'{int(col)}')
    ax.set_xlabel('Month')
    ax.set_ylabel('Crime Count')
    ax.set_title('Crime Trend by Year')
    ax.legend()
    ax.grid(True, alpha=0.3)
    return fig

def chart_crime_breakdown(by_type_df):
    fig, ax = plt.subplots(figsize=(10, 5))
    sorted_df = by_type_df.sort_values('count')
    ax.barh(sorted_df['crime_type'], sorted_df['count'], color='steelblue')
    ax.set_xlabel('Incident Count')
    ax.set_title('Crime Type Breakdown')
    return fig

def chart_district_heatmap(df):
    pivot = df.pivot_table(
        values='incident_id',
        index='district',
        columns='crime_type',
        aggfunc='count',
        fill_value=0
    )
    fig, ax = plt.subplots(figsize=(11, 5))
    sns.heatmap(pivot, annot=True, fmt='d', cmap='YlOrRd', ax=ax, cbar_kws={'label': 'Count'})
    ax.set_title('District vs Crime Type Heatmap')
    return fig

def chart_hotspot_scores(hotspot_df):
    fig, ax = plt.subplots(figsize=(10, 5))
    colors = {'Low': 'green', 'Medium': 'orange', 'High': 'red'}
    color_list = [colors[t] for t in hotspot_df['risk_tier']]
    ax.barh(hotspot_df['district'].astype(str), hotspot_df['hotspot_score'], color=color_list)
    ax.set_xlabel('Hotspot Score')
    ax.set_title('District Risk Hotspot Scores')
    ax.axvline(0, color='black', linewidth=0.8, linestyle='--', alpha=0.5)
    return fig

def chart_hourly_dist(hourly_df):
    hourly_totals = hourly_df.sum(axis=1)
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.bar(hourly_totals.index, hourly_totals.values, color='steelblue', alpha=0.7)
    ax.set_xlabel('Hour of Day')
    ax.set_ylabel('Crime Count')
    ax.set_title('Crimes by Hour of Day')
    ax.set_xticks(range(0, 24, 2))
    return fig

def chart_resolution_rate(by_type_df):
    fig, ax = plt.subplots(figsize=(10, 5))
    sorted_df = by_type_df.sort_values('resolve_rate')
    ax.barh(sorted_df['crime_type'], sorted_df['resolve_rate'] * 100, color='teal')
    ax.set_xlabel('Resolution Rate (%)')
    ax.set_title('Resolution Rate by Crime Type')
    ax.set_xlim(0, 100)
    return fig

def build_dashboard(df):
    from analysis import by_crime_type, by_district, monthly_trend, hourly_pivot, hotspot_score

    by_type = by_crime_type(df)
    monthly = monthly_trend(df)
    hourly = hourly_pivot(df)
    hotspots = hotspot_score(df)

    charts = [
        ('Crime Trend by Year', chart_yearly_trend(monthly)),
        ('Crime Type Breakdown', chart_crime_breakdown(by_type)),
        ('District vs Crime Type', chart_district_heatmap(df)),
        ('Hotspot Risk Scores', chart_hotspot_scores(hotspots)),
        ('Hour of Day Distribution', chart_hourly_dist(hourly)),
        ('Resolution Rate by Type', chart_resolution_rate(by_type)),
    ]

    kpis = [
        ('Total Incidents', f"{len(df):,}"),
        ('Most Common Crime', by_type.iloc[0]['crime_type']),
        ('Avg Resolution Time', f"{df['response_mins'].mean():.1f} min"),
        ('Overall Resolve Rate', f"{df['resolved'].mean()*100:.1f}%"),
    ]

    save_html(charts, 'Crime Data Analytics Dashboard', kpis, 'outputs/crime_dashboard.html')
