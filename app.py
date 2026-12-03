import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# -----------------------------------------------------------------------------
# 1. PAGE CONFIGURATION & CUSTOM STYLING (DARK NAVY & GOLD THEME)
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Executive Sales BI Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Palette Constants
NAVY_BG = "#0A192F"
CARD_BG = "#112240"
GOLD_ACCENT = "#D4AF37"
GOLD_LIGHT = "#F3E5AB"
TEXT_PRIMARY = "#CCD6F6"
TEXT_SECONDARY = "#8892B0"
PROFIT_GREEN = "#64FFDA"
LOSS_RED = "#FF6B6B"

st.markdown(f"""
<style>
    /* Main App Background */
    .stApp {{
        background-color: {NAVY_BG};
        color: {TEXT_PRIMARY};
    }}
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {{
        background-color: {CARD_BG};
        border-right: 1px solid rgba(212, 175, 55, 0.25);
    }}
    
    /* Headers */
    h1, h2, h3 {{
        color: {GOLD_ACCENT} !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }}
    
    /* KPI Metric Cards */
    div[data-testid="stMetric"] {{
        background-color: {CARD_BG};
        border: 1px solid rgba(212, 175, 55, 0.35);
        border-left: 5px solid {GOLD_ACCENT};
        padding: 18px 20px;
        border-radius: 10px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35);
    }}
    div[data-testid="stMetricLabel"] > div {{
        color: {TEXT_SECONDARY} !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
    }}
    div[data-testid="stMetricValue"] > div {{
        color: #FFFFFF !important;
        font-size: 1.85rem !important;
        font-weight: 700 !important;
    }}
    
    /* Custom Insight Box */
    .insight-card {{
        background-color: {CARD_BG};
        border: 1px solid rgba(212, 175, 55, 0.3);
        border-radius: 10px;
        padding: 18px;
        margin-bottom: 12px;
    }}
    .insight-title {{
        color: {GOLD_ACCENT};
        font-weight: 700;
        font-size: 1.05rem;
        margin-bottom: 6px;
    }}
    
    /* Download Button */
    .stDownloadButton > button {{
        background-color: {GOLD_ACCENT} !important;
        color: {NAVY_BG} !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.5rem 1.2rem !important;
    }}
    .stDownloadButton > button:hover {{
        background-color: {GOLD_LIGHT} !important;
        color: {NAVY_BG} !important;
    }}
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. DATA LOADING & CACHING
# -----------------------------------------------------------------------------
@st.cache_data
def load_data(filepath: str) -> pd.DataFrame:
    try:
        df = pd.read_csv(filepath, encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(filepath, encoding="latin1")
        
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])
    df["Year-Month"] = df["Order Date"].dt.to_period("M").astype(str)
    df["Profit Margin (%)"] = (df["Profit"] / df["Sales"]) * 100
    return df

DATA_PATH = "data/sales_data.csv"

try:
    raw_df = load_data(DATA_PATH)
except FileNotFoundError:
    st.error(f"⚠️ Dataset not found at `{DATA_PATH}`. Please ensure `sales_data.csv` is inside the `data/` folder.")
    st.stop()

# -----------------------------------------------------------------------------
# 3. SIDEBAR FILTERS
# -----------------------------------------------------------------------------
st.sidebar.markdown("## 🎯 Executive Filters")
st.sidebar.markdown("Slice performance metrics dynamically across time, geography, and product lines.")

# Date Range Filter
min_date = raw_df["Order Date"].min().date()
max_date = raw_df["Order Date"].max().date()

date_range = st.sidebar.date_input(
    "📅 Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Handle single-date selection while user is picking range
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = end_date = date_range[0] if isinstance(date_range, tuple) else date_range

# Region Filter
all_regions = sorted(raw_df["Region"].unique().tolist())
selected_regions = st.sidebar.multiselect(
    "🌍 Region",
    options=all_regions,
    default=all_regions
)

# Category Filter
all_categories = sorted(raw_df["Category"].unique().tolist())
selected_categories = st.sidebar.multiselect(
    "📦 Product Category",
    options=all_categories,
    default=all_categories
)

st.sidebar.markdown("---")
st.sidebar.caption("Built with Streamlit & Plotly • Executive BI Portfolio Project")

# Apply Filters
filtered_df = raw_df[
    (raw_df["Order Date"].dt.date >= start_date) &
    (raw_df["Order Date"].dt.date <= end_date) &
    (raw_df["Region"].isin(selected_regions)) &
    (raw_df["Category"].isin(selected_categories))
]

# -----------------------------------------------------------------------------
# 4. HEADER & EMPTY STATE HANDLING
# -----------------------------------------------------------------------------
st.title("📊 Executive Sales Performance Dashboard")
st.markdown(
    f"<span style='color:{TEXT_SECONDARY}; font-size:1.05rem;'>"
    f"Interactive Business Intelligence overview covering <b>{start_date}</b> to <b>{end_date}</b></span>",
    unsafe_allow_html=True
)
st.markdown("---")

if filtered_df.empty:
    st.warning("⚠️ **No data matches your current filter selection.** Please adjust the Date Range, Region, or Category filters in the sidebar to view insights.")
    st.stop()

# -----------------------------------------------------------------------------
# 5. EXECUTIVE KPI CARDS
# -----------------------------------------------------------------------------
total_revenue = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
aov = total_revenue / total_orders if total_orders > 0 else 0.0
profit_margin = (total_profit / total_revenue * 100) if total_revenue > 0 else 0.0

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric(
        label="💰 Total Revenue",
        value=f"${total_revenue:,.2f}",
        delta=f"{len(filtered_df):,} Line Items"
    )

with kpi2:
    st.metric(
        label="📈 Net Profit",
        value=f"${total_profit:,.2f}",
        delta=f"{profit_margin:.1f}% Margin"
    )

with kpi3:
    st.metric(
        label="🛒 Total Orders",
        value=f"{total_orders:,}",
        delta=f"{filtered_df['Quantity'].sum():,} Units Sold"
    )

with kpi4:
    st.metric(
        label="🏷️ Average Order Value (AOV)",
        value=f"${aov:,.2f}",
        delta="Per Unique Order"
    )

st.markdown("<br>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 6. PLOTLY INTERACTIVE VISUALIZATIONS
# -----------------------------------------------------------------------------
# Row 1: Monthly Sales & Profit Trend
st.subheader("📈 Monthly Revenue & Profit Trajectory")
monthly_trend = (
    filtered_df.groupby("Year-Month", as_index=False)[["Sales", "Profit"]]
    .sum()
    .sort_values("Year-Month")
)

fig_trend = go.Figure()
fig_trend.add_trace(go.Scatter(
    x=monthly_trend["Year-Month"],
    y=monthly_trend["Sales"],
    mode="lines+markers",
    name="Revenue ($)",
    line=dict(color=GOLD_ACCENT, width=3),
    marker=dict(size=6, color=GOLD_LIGHT),
    fill="tozeroy",
    fillcolor="rgba(212, 175, 55, 0.12)"
))
fig_trend.add_trace(go.Scatter(
    x=monthly_trend["Year-Month"],
    y=monthly_trend["Profit"],
    mode="lines+markers",
    name="Profit ($)",
    line=dict(color=PROFIT_GREEN, width=2.5, dash="dot"),
    marker=dict(size=5, color=PROFIT_GREEN)
))
fig_trend.update_layout(
    paper_bgcolor=CARD_BG,
    plot_bgcolor=CARD_BG,
    font=dict(color=TEXT_PRIMARY),
    xaxis=dict(title="Month", showgrid=False, tickangle=-45),
    yaxis=dict(title="Amount (USD)", gridcolor="rgba(255,255,255,0.08)"),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    hovermode="x unified",
    margin=dict(l=20, r=20, t=40, b=20),
    height=380
)
st.plotly_chart(fig_trend, use_container_width=True)

# Row 2: Category Comparison & Regional Performance
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("📦 Category Performance (Sales vs. Profit)")
    cat_perf = (
        filtered_df.groupby("Category", as_index=False)[["Sales", "Profit"]]
        .sum()
        .sort_values("Sales", ascending=False)
    )
    fig_cat = go.Figure(data=[
        go.Bar(name="Sales ($)", x=cat_perf["Category"], y=cat_perf["Sales"], marker_color=GOLD_ACCENT),
        go.Bar(name="Profit ($)", x=cat_perf["Category"], y=cat_perf["Profit"], marker_color=PROFIT_GREEN)
    ])
    fig_cat.update_layout(
        barmode="group",
        paper_bgcolor=CARD_BG,
        plot_bgcolor=CARD_BG,
        font=dict(color=TEXT_PRIMARY),
        xaxis=dict(title="Category", showgrid=False),
        yaxis=dict(title="USD ($)", gridcolor="rgba(255,255,255,0.08)"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=20, r=20, t=40, b=20),
        height=370
    )
    st.plotly_chart(fig_cat, use_container_width=True)

with col_right:
    st.subheader("🌍 Regional Revenue & Profitability")
    reg_perf = (
        filtered_df.groupby("Region", as_index=False)[["Sales", "Profit"]]
        .sum()
        .sort_values("Sales", ascending=True)
    )
    fig_reg = px.bar(
        reg_perf,
        x="Sales",
        y="Region",
        orientation="h",
        color="Profit",
        color_continuous_scale=["#FF6B6B", "#D4AF37", "#64FFDA"],
        text_auto=".2s"
    )
    fig_reg.update_layout(
        paper_bgcolor=CARD_BG,
        plot_bgcolor=CARD_BG,
        font=dict(color=TEXT_PRIMARY),
        xaxis=dict(title="Total Sales ($)", gridcolor="rgba(255,255,255,0.08)"),
        yaxis=dict(title="", showgrid=False),
        coloraxis_colorbar=dict(title="Profit ($)"),
        margin=dict(l=20, r=20, t=40, b=20),
        height=370
    )
    st.plotly_chart(fig_reg, use_container_width=True)

# -----------------------------------------------------------------------------
# 7. AUTOMATED EXECUTIVE INSIGHTS
# -----------------------------------------------------------------------------
st.subheader("💡 Automated Executive Insights")

# Compute best/worst performers dynamically from filtered data
subcat_profit = filtered_df.groupby("Sub-Category")["Profit"].sum().sort_values(ascending=False)
best_subcat = subcat_profit.index[0]
best_subcat_val = subcat_profit.iloc[0]
worst_subcat = subcat_profit.index[-1]
worst_subcat_val = subcat_profit.iloc[-1]

reg_sales = filtered_df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
top_region = reg_sales.index[0]
top_region_share = (reg_sales.iloc[0] / total_revenue) * 100
lowest_region = reg_sales.index[-1]
lowest_region_share = (reg_sales.iloc[-1] / total_revenue) * 100

ins1, ins2, ins3 = st.columns(3)

with ins1:
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-title">🏆 Top Profit Driver</div>
        <b>{best_subcat}</b> leads profitability in the current view, generating 
        <span style="color:{PROFIT_GREEN}; font-weight:700;">${best_subcat_val:,.2f}</span> in net profit.
    </div>
    """, unsafe_allow_html=True)

with ins2:
    status_color = LOSS_RED if worst_subcat_val < 0 else GOLD_LIGHT
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-title">⚠️ Margin Bottleneck</div>
        <b>{worst_subcat}</b> shows the weakest bottom-line performance at 
        <span style="color:{status_color}; font-weight:700;">${worst_subcat_val:,.2f}</span>, requiring discount or pricing review.
    </div>
    """, unsafe_allow_html=True)

with ins3:
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-title">🧭 Regional Concentration</div>
        <b>{top_region}</b> captures <b>{top_region_share:.1f}%</b> of total revenue, while 
        <b>{lowest_region}</b> trails at <b>{lowest_region_share:.1f}%</b>.
    </div>
    """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 8. DATA PREVIEW & CSV EXPORT
# -----------------------------------------------------------------------------
st.markdown("---")
col_exp1, col_exp2 = st.columns([3, 1])

with col_exp1:
    st.subheader("📥 Filtered Dataset Export")
    st.caption(f"Showing top 10 rows of {len(filtered_df):,} filtered records.")

with col_exp2:
    csv_bytes = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download Filtered CSV",
        data=csv_bytes,
        file_name="filtered_executive_sales_data.csv",
        mime="text/csv",
        use_container_width=True
    )

st.dataframe(
    filtered_df[["Order Date", "Order ID", "Region", "Category", "Sub-Category", "Sales", "Quantity", "Discount", "Profit"]].head(10),
    use_container_width=True
)