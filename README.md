# 🌫️ Air Quality Analysis — India (2015–2020)
### INT375: Data Science Toolbox | CA-2 Project | Lovely Professional University

---

## 📌 Project Overview

This project performs **Exploratory Data Analysis (EDA)** on India's air quality data from 2015 to 2020 using the `city_day.csv` dataset. It covers data cleaning, visualization, correlation analysis, outlier detection, and seasonal trend analysis across major Indian cities.

---

## 🎯 Objectives

| # | Objective | Graph |
|---|-----------|-------|
| 1 | Analyze year-wise AQI trends across major Indian cities | Fig 1 — Line Plot |
| 2 | Examine statistical relationships between key pollutants and AQI | Fig 2 — Correlation Heatmap |
| 3 | Compare AQI distribution and detect outliers city-wise using IQR | Fig 3 — Boxplot |
| 4 | Categorize AQI records into CPCB standard buckets and visualize frequency | Fig 4 — Bar Chart |
| 5 | Visualize relationship between PM2.5 concentration and AQI | Fig 5 — Scatter Plot |
| 6 | Identify seasonal and monthly AQI patterns across years | Fig 6 — Seasonal Heatmap |

---

## 📂 Dataset

- **Name:** `city_day.csv`
- **Source:** [Kaggle — Air Quality Data in India](https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india)
- **Records:** ~29,000+ daily readings
- **Cities Covered:** Delhi, Mumbai, Bengaluru, Kolkata, Chennai, Hyderabad, Patna, Lucknow, Jaipur, Ahmedabad
- **Columns:** Date, City, PM2.5, PM10, NO, NO2, NOx, NH3, CO, SO2, O3, Benzene, Toluene, Xylene, AQI, AQI\_Bucket

---

## 🗂️ Project Structure

```
CA_2_Project/
│
├── city_day.csv               # Dataset
├── main.py                    # Main analysis script (all 6 graphs)
├── air_report_updated.docx    # IEEE format project report
│
├── figures/
│   ├── fig1_trend.png         # Yearly AQI Trend
│   ├── fig2_heatmap.png       # Correlation Heatmap
│   ├── fig3_boxplot.png       # City-wise Boxplot
│   ├── fig4_buckets.png       # AQI Category Bar Chart
│   ├── fig5_scatter.png       # PM2.5 vs AQI Scatter
│   └── fig6_seasonal.png      # Seasonal Heatmap
│
└── README.md
```

---

## 📊 Graphs Explained

### Fig 1 — Yearly Average AQI Trend (Line Plot)
- **Unit III:** Data Visualization with Matplotlib
- Plots year-wise mean AQI for 5 cities (2015–2020)
- Shows improving/worsening air quality trends over time

### Fig 2 — Correlation Heatmap
- **Unit IV:** Exploratory Data Analysis — Correlation & Covariance
- Computes Pearson correlation between PM2.5, PM10, NO2, NOx, CO, SO2, AQI
- Identifies which pollutants most strongly influence AQI

### Fig 3 — City-wise AQI Boxplot
- **Unit IV:** Outlier Detection using IQR method
- Compares AQI spread across 5 cities
- Marks Poor (200) and Moderate (100) threshold lines

### Fig 4 — AQI Category Bar Chart
- **Unit III:** Visualization + Unit II: Data Manipulation (pd.cut)
- Categorizes AQI into 6 CPCB standard buckets
- Shows count of records per category (Good → Severe)

### Fig 5 — PM2.5 vs AQI Scatter Plot
- **Unit IV:** Correlation Analysis
- Visualizes relationship between PM2.5 concentration and AQI
- Assesses PM2.5 as a dominant AQI contributor

### Fig 6 — Seasonal AQI Heatmap (Year × Month)
- **Unit III:** Advanced Visualization with Seaborn
- Pivot table of mean AQI across Year and Month
- Highlights winter months (Jan–Feb) as consistently high pollution period

---

## 🗺️ Syllabus Mapping (INT375)

| Unit | Topic | Used In |
|------|-------|---------|
| Unit I | Data Collection — CSV loading | Dataset loading |
| Unit II | Pandas — Data Cleaning, pd.cut, groupby | All figures |
| Unit III | Matplotlib & Seaborn — Line, Bar, Heatmap | Fig 1, 4, 6 |
| Unit IV | EDA — Correlation, Outlier Detection (IQR) | Fig 2, 3, 5 |
| Unit VI | CRISP-DM — Scatter analysis | Fig 5 |

---

## ▶️ How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/CA_2_Project.git
cd CA_2_Project
```

### 2. Install Dependencies
```bash
pip install pandas numpy matplotlib seaborn
```

### 3. Run the Script
```bash
python main.py
```
> Make sure `city_day.csv` is in the same folder as `main.py`

### 4. Output
All 6 figures will be saved as PNG files in the project directory.

---

## 🛠️ Libraries Used

| Library | Purpose |
|---------|---------|
| `pandas` | Data loading, cleaning, groupby, pivot_table |
| `numpy` | Numerical operations |
| `matplotlib` | Line plot, bar chart, scatter plot |
| `seaborn` | Heatmap, boxplot |

## 📄 License
This project is for academic purposes under INT375 — Data Science Toolbox, LPU (Session 2025–26).
