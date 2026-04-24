import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Loading and cleaning
df = pd.read_csv("D:/fd/SEM-4/INT-375 DS - Python/CA_2_Project/city_day.csv")

df['Date']  = pd.to_datetime(df['Date'], dayfirst=True)
df['Year']  = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df = df.dropna(subset=['AQI'])

print(df.info())
print(df.describe())


# ========================================================
# FIG 1 - Line Plot: Yearly AQI Trend
# Objetive-1 To analyze the year-wise change in average AQI across major Indian cities from
# 2015 to 2020 and identify improving or worsening air quality trends over time.
# ========================================================
cities = ['Delhi', 'Mumbai', 'Bengaluru', 'Kolkata', 'Chennai']
df_cities = df[df['City'].isin(cities)]

yearly_avg = df_cities.groupby(['City', 'Year'])['AQI'].mean().reset_index()

plt.figure(figsize=(10, 5))
for city in cities:
    city_data = yearly_avg[yearly_avg['City'] == city]
    plt.plot(city_data['Year'], city_data['AQI'], marker='o', label=city)

plt.title('Yearly Average AQI (5 Cities)')
plt.xlabel('Year')
plt.ylabel('Average AQI')
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig('fig1_trend.png', dpi=150)
plt.show()


# ========================================================
# FIG 2 - Heatmap: Correlation of Pollutants
# Objective-2 To examine the statistical relationship between key air pollutants
# (PM2.5, PM10, NO2, NOx, CO, SO2) and AQI using a correlation matrix, identifying
# which pollutants most strongly influence air quality.
# ========================================================
cols = ['PM2.5', 'PM10', 'NO2', 'NOx', 'CO', 'SO2', 'AQI']
df_corr = df[cols].dropna()

corr_matrix = df_corr.corr()
print("\nCorrelation Matrix:")
print(corr_matrix)

plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='YlOrRd', linewidths=0.5)
plt.title('Correlation Between Pollutants and AQI')
plt.tight_layout()
plt.savefig('fig2_heatmap.png', dpi=150)
plt.show()


# ========================================================
# FIG 3 - Boxplot: City-wise AQI Distribution
# Objective-3 To compare the distribution and spread of AQI values across 5 major
# Indian cities, detect outliers using the IQR method, and identify cities consistently
# exceeding Poor (200) and Moderate (100) thresholds.
# ========================================================
df_box = df[df['City'].isin(cities)]

Q1 = df_box['AQI'].quantile(0.25)
Q3 = df_box['AQI'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
print("\nAQI Outlier Bounds:")
print("Q1:", Q1, " Q3:", Q3, " IQR:", IQR)
print("Lower Bound:", lower_bound, " Upper Bound:", upper_bound)

plt.figure(figsize=(10, 5))
sns.boxplot(data=df_box, x='City', y='AQI', palette='Set2')
plt.axhline(200, color='red',    linestyle='--', label='Poor threshold (200)')
plt.axhline(100, color='orange', linestyle='--', label='Moderate threshold (100)')
plt.title('AQI Distribution by City')
plt.xlabel('City')
plt.ylabel('AQI')
plt.legend()
plt.tight_layout()
plt.savefig('fig3_boxplot.png', dpi=150)
plt.show()


# ========================================================
# FIG 4 - Bar + Pie: AQI Category Distribution
#To categorize all AQI records into standard CPCB buckets (Good, Satisfactory,
# Moderate, Poor, Very Poor, Severe) and visualize the frequency distribution to
# understand overall air quality across India from 2015–2020.
# ========================================================
bins   = [0, 50, 100, 200, 300, 400, float('inf')]
labels = ['Good', 'Satisfactory', 'Moderate', 'Poor', 'Very Poor', 'Severe']
df['AQI_Bucket'] = pd.cut(df['AQI'], bins=bins, labels=labels)

bucket_counts = df['AQI_Bucket'].value_counts().reindex(labels)
print("\nAQI Category Counts:")
print(bucket_counts)

colors = ['green', 'lightgreen', 'gold', 'orange', 'red', 'purple']

plt.figure(figsize=(8, 5))
plt.bar(labels, bucket_counts, color=colors, edgecolor='black')
plt.title('AQI Category Analysis (2015-2020)')
plt.xlabel('AQI Bucket')
plt.ylabel('Number of Records')
for i, val in enumerate(bucket_counts):
    plt.text(i, val + 50, str(val), ha='center', fontsize=9)
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('fig4_buckets.png', dpi=150)
plt.show()

# ========================================================
# FIG 5 - Scatter Plot: PM2.5 vs AQI
# Objective-5 To visualize the relationship between PM2.5 concentration and AQI
# values and assess whether PM2.5 is a dominant contributor to overall air quality
# index through scatter analysis. 
# ========================================================
df_scatter = df[['PM2.5', 'AQI']].dropna()

print("\nCorrelation PM2.5 vs AQI:")
print(df_scatter.corr())

plt.figure(figsize=(8, 5))
plt.scatter(df_scatter['PM2.5'], df_scatter['AQI'], alpha=0.2, color='steelblue', s=10)
plt.title('PM2.5 vs AQI')
plt.xlabel('PM2.5 Concentration (µg/m³)')
plt.ylabel('AQI')
plt.grid(True)
plt.tight_layout()
plt.savefig('fig5_scatter.png', dpi=150)
plt.show()


# ========================================================
# FIG 6 - Heatmap: Seasonal AQI (Year x Month)
# Objective-6 To identify seasonal and monthly patterns in mean AQI across years,
# highlighting which months (winter/summer) consistently show higher or lower pollution levels.
# ========================================================
pivot = df.pivot_table(values='AQI', index='Year', columns='Month', aggfunc='mean')

month_names = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
pivot.columns = month_names[:len(pivot.columns)]

print("\nSeasonal AQI Pivot Table:")
print(pivot)

plt.figure(figsize=(12, 5))
sns.heatmap(pivot, annot=True, fmt='.0f', cmap='YlOrRd', linewidths=0.5)
plt.title('Seasonal AQI Patterns (Year x Month)')
plt.xlabel('Month')
plt.ylabel('Year')
plt.tight_layout()
plt.savefig('fig6_seasonal.png', dpi=150)
plt.show()

print("\nDone! All 6 figures saved.")