# Executive-BI-Dashboard
# 📊 Executive Sales BI Dashboard

An interactive, executive-grade Business Intelligence web application built with **Python**, **Streamlit**, and **Plotly** to analyze retail sales performance, profitability drivers, and regional growth opportunities.

🔗 **Live Demo:** `[Insert your Streamlit Cloud URL here after deployment]`

---

## 🎯 Project Overview
This dashboard empowers executives and commercial managers to slice 4 years of retail transaction data (`9,994` records across `5,009` unique orders) dynamically by **Order Date**, **Region**, and **Product Category**. Designed with an executive **Dark Navy & Gold** aesthetic, it surfaces real-time KPIs, interactive visualizations, automated anomaly/performance callouts, and filtered CSV exports.

---

## ✨ Key Features
- **Executive KPI Scorecards:** Real-time calculation of **Total Revenue ($2.30M)**, **Net Profit ($286.40K)**, **Total Orders (5,009)**, and **Average Order Value ($458.61)**.
- **Interactive Multi-Dimensional Filtering:** Sidebar controls for Date Range, Geographic Region (`West`, `East`, `Central`, `South`), and Product Category (`Technology`, `Office Supplies`, `Furniture`).
- **Dynamic Plotly Visualizations:**
  - *Monthly Revenue & Profit Trajectory* with unified hover tooltips.
  - *Category Performance Comparison* (Grouped Sales vs. Net Profit).
  - *Regional Revenue & Profitability* horizontal bar chart with profit-scale color encoding.
- **Automated Executive Insights:** Dynamic rule-based cards identifying the highest profit-generating sub-category, bottom-line bottlenecks, and regional revenue concentration.
- **Performance & Resilience:** Uses `@st.cache_data` for sub-second filtering, handles empty filter states gracefully, and supports one-click filtered CSV downloads.

---

## 💡 Strategic Business Recommendations

Based on exploratory analysis of the full dataset (`2014–2017`), leadership should prioritize three immediate actions:

1. **Restructure Discount Policies on Furniture (`Tables` & `Bookcases`):**
   - While **Furniture** generates **$742.0K** in revenue (32.3% of total sales), it yields only **$18.5K** in profit (2.5% margin) compared to **Technology** (17.4% margin). Specifically, **Tables (-$17,725)** and **Bookcases (-$3,473)** operate at a net loss due to aggressive discounting (orders with discounts >20% average **-$97.18** in profit vs. **+$49.04** for low/no-discount orders). **Action:** Cap maximum promotional discounts on Tables and Bookcases at 15% and bundle them with high-margin Office Supplies.
2. **Scale High-Margin Technology Sub-Categories (`Copiers` & `Phones`):**
   - **Technology** drives **$145.5K** in net profit, led by **Copiers ($55.6K profit)** and **Phones ($44.5K profit)**. **Action:** Reallocate Q4 marketing budget toward B2B corporate accounts for Copiers and Phones to maximize return on ad spend (ROAS).
3. **Audit Central Region Operations & Expand South Region Market Share:**
   - The **West** region leads with **$725.5K** in sales and **$108.4K** in profit (14.9% margin), whereas the **Central** region generates **$501.2K** in sales but only **$39.7K** in profit (7.9% margin) due to heavy discounting. Meanwhile, the **South** region accounts for only **17.1%** of total company revenue. **Action:** Standardize Central region pricing guardrails to match West region margins and launch targeted customer acquisition campaigns in the South.

---

## 🛠️ Tech Stack & Project Structure
- **Frontend & Framework:** Streamlit
- **Data Manipulation:** Pandas
- **Data Visualization:** Plotly Express & Plotly Graph Objects

```text
Executive-BI-Dashboard/
├── app.py                 # Main Streamlit application & UI logic
├── data/
│   └── sales_data.csv     # Retail Superstore dataset (9,994 records)
├── requirements.txt       # Python dependencies
├── .gitignore             # Git ignore rules
└── README.md              # Project documentation & business insights
