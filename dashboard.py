import pandas as pd
import numpy as np
import matplotlib as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# PAGE SETTINGS
st.set_page_config(
    page_title = "Amazon Product Analytics",
    page_icon = "🛒",
    layout = "wide"
)
# DASHBOARD STYLE
st.markdown("""
<style>
.stdashboard{
 background-color: #0F172A;
    color: white;
}
.main-title {
    font-size: 42px;
    font-weight: bold;
    text-align: center;
    color: #38BDF8;
}

.sub-title {
    text-align: center;
    font-size: 18px;
    color: #CBD5E1;
    margin-bottom: 30px;
}

.section-title {
    font-size: 26px;
    font-weight: bold;
    color: #FACC15;
    margin-top: 25px;
    margin-bottom: 15px;
}

div[data-testid="stMetric"] {
    background-color: #1E293B;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #334155;
}

div[data-testid="stMetricLabel"] {
    color: #94A3B8;
}

div[data-testid="stMetricValue"] {
    color: #38BDF8;
}

</style>
""", unsafe_allow_html=True)
#LOAD DATA 
df = pd.read_csv(r"D:\Projects\Amazon\Amazan_Data_analysis\amazon_cleaned.csv")
# TITLE
st.markdown(
    '<div class="main-title">🛒 AMAZON PRODUCT ANALYTICS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Product & Customer Insights Dashboard</div>',
    unsafe_allow_html=True
)
# SIDEBAR FILTER
st.sidebar.title("🔎 Dashboard Filters")
categories = ["All"] + sorted(
    df["main_category"].dropna().unique().tolist()
)
selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)
if selected_category != "All":
    filtered_df = df[
        df["main_category"] == selected_category
    ]
else:
    filtered_df = df.copy()
# KPI CALCULATIONS
total_products = filtered_df["product_id"].nunique()
avg_rating = filtered_df["rating"].mean()
avg_discount = filtered_df["discount_percentage"].mean()
avg_price = filtered_df["discounted_price"].mean()
total_reviews = filtered_df["rating_count"].sum()
avg_saving = filtered_df["price_saving"].mean()
#KPI CARDS
st.markdown(
    '<div class= "section-title"> 📊 KPI OVERVIEW</div>',
    unsafe_allow_html=True
)
col1 ,col2, col3 = st.columns(3)
with col1:
    st.metric(
        "Total Products",
        f"{total_products:,}"
    )

with col2:
    st.metric(
        "Average Rating",
        f"{avg_rating:.2f} ⭐"
    )

with col3:
    st.metric(
        "Average Discount",
        f"{avg_discount:.1f}%"
    )


col4, col5, col6 = st.columns(3)

with col4:
    st.metric(
        "Average Price",
        f"₹{avg_price:,.0f}"
    )

with col5:
    st.metric(
        "Total Reviews",
        f"{total_reviews:,.0f}"
    )

with col6:
    st.metric(
        "Average Saving",
        f"₹{avg_saving:,.0f}"
    )
# CATEGORY INSIGHTS
st.markdown(
    '<div class= "section-title"> 📦 CATEGORY INSIGHTS</div>',
    unsafe_allow_html=True
)
col1,col2 = st.columns(2)
# TREEMAP
category_count = (
    filtered_df
    .groupby("main_category")
    .size()
    .reset_index(name= "product_count")
)
fig1 = px.treemap(
    category_count,
    path = ["main_category"],
    values="product_count",
    title="Product Distribution by Category",
    color="product_count",
    color_continuous_scale="Blues"
)
fig1.update_layout(
    paper_bgcolor = "#1E293B",
    plot_bgcolor="#1E293B",
    font_color="white"
)
col1.plotly_chart(
    fig1,
    use_container_width = True
)
# BUBBLE CHART
bubble_data = (
    filtered_df
    .groupby("main_category")
    .agg(
        avg_price=("discounted_price", "mean"),
        avg_rating=("rating", "mean"),
        total_reviews=("rating_count", "sum")
    ).reset_index()
)
fig2 = px.scatter(
    bubble_data,
    x="avg_price",
    y="avg_rating",
    size="total_reviews",
    color="main_category",
    hover_name="main_category",
    title="Price, Rating & Reviews",
    size_max=60,
    color_discrete_sequence=px.colors.qualitative.Set2
)
fig2.update_layout(
    paper_bgcolor="#1E293B",
    plot_bgcolor="#1E293B",
    font_color="white"
)
col2.plotly_chart(
    fig2,
    use_container_width=True
)
# PRODUCT PERFORMANCE
st.markdown(
    '<div class= "section-title"> 📈 PRODUCT PERFORMANCE</div>',
    unsafe_allow_html=True
)
col1,col2 = st.columns(2)
# BOX PLOT
fig3 = px.box(
    filtered_df,
    x="main_category",
    y="discounted_price",
    color="main_category",
    title="Price Distribution by Category",
    color_discrete_sequence=px.colors.qualitative.Bold
)
fig3.update_layout(
    paper_bgcolor="#1E293B",
    plot_bgcolor="#1E293B",
    font_color="white"
)
col1.plotly_chart(
    fig3,
    use_container_width=True
)
# VIOLIN PLOT
fig4 = px.violin(
    filtered_df,
    x="main_category",
    y="discounted_price",
    color="main_category",
    box=True,
    points=False,
    title="Rating Distribution by Category",
    color_discrete_sequence=px.colors.qualitative.Pastel
)
fig4.update_layout(
    paper_bgcolor="#1E293B",
    plot_bgcolor="#1E293B",
    font_color="white"
)
col2.plotly_chart(
    fig4,
    use_container_width=True
)
# CATEGORY ANALYSIS
st.markdown(
    '<div class= "section-title"> 🌐 CATEGORY ANALYSIS</div>',
    unsafe_allow_html=True
)
col1,col2 = st.columns(2)
# SUNBURST
sunbust_data = (
    filtered_df
    .groupby(
        [
            "categroy_level1",
            "categroy_level2",
            "categroy_level3"
        ]
    )
    .size()
    .reset_index(name="product_count")
)
fig5 = px.sunburst(
    sunbust_data,
    path=[
        "categroy_level1",
        "categroy_level2",
        "categroy_level3"
    ],
    values="product_count",
    title="Category Hierarchy",
    color="product_count",
    color_continuous_scale="Turbo"
)
fig5.update_layout(
    paper_bgcolor="#1E293B",
    plot_bgcolor="#1E293B",
    font_color="white"
)
col1.plotly_chart(
    fig5,
    use_container_width=True
)
radar_data = (
    filtered_df
    .groupby("main_category")
    .agg(
        Rating=("rating", "mean"),
        Discount=("discount_percentage", "mean"),
        Reviews=("rating_count", "mean")
    )
    .reset_index()
)
selected_category_radar = st.selectbox(
    "Select Category for Radar",
    radar_data["main_category"]
)
selected = radar_data[
    radar_data["main_category"] == selected_category_radar
].iloc[0]
# Normalize values for radar
max_reviews = radar_data["Reviews"].max()
radar_values = [
    selected["Rating"] / 5 * 100,
    selected["Discount"],
    selected["Reviews"] / max_reviews * 100
]
radar_categories = [
    "Rating",
    "Discount",
    "Reviews"
]
fig6 = go.Figure()
fig6.add_trace(
    go.Scatterpolar(
        r=radar_values + [radar_values[0]],
        theta=radar_categories + [radar_categories[0]],
        fill="toself",
        name=selected_category_radar,
        line=dict(color="#38BDF8"),
        fillcolor="rgba(56,189,248,0.35)"
    )
)
fig6.update_layout(
    polar=dict(
        bgcolor="#1E293B",
        radialaxis=dict(
            visible=True,
            range=[0, 100],
            color="white"
        ),
        angularaxis=dict(
            color="white"
        )
    ),
    paper_bgcolor="#1E293B",
    font_color="white",
    title=f"Performance Radar - {selected_category_radar}"
)
col2.plotly_chart(
    fig6,
    use_container_width=True
)
# FOOTER
st.markdown("---")
st.markdown(
    "<center>Amazon Product Analytics | Python + Pandas + Plotly + Streamlit</center>",
    unsafe_allow_html=True
)