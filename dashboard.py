import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("Retail Performance Intelligence Dashboard")
st.caption("Analytics by Mahbub Alahi Munna")

df = pd.read_csv("Retail_shop_Dataset_for_Dashboard.csv")

location_filter = st.selectbox(
    "Select Location",
    df["location"].unique()
)

## Line Chart
monthly_orders = df.groupby("month")["total_orders"].sum().reset_index()

line_fig = px.line(
    monthly_orders,
    x="month",
    y="total_orders",
    markers=True,
    title="Monthly Orders Trend"
)


## Bar chart
bar_data = df.groupby("category")["cart_value"].sum().reset_index()

bar_fig = px.bar(
    bar_data,
    x="category",
    y="cart_value",
    title="Cart Value by Category"
)

## Histogram
hist_fig = px.histogram(
    df,
    x="cart_value",
    nbins=30,
    title="Cart Value Distribution"
)

## Scatter+Trendline
scatter_fig = px.scatter(
    df,
    x="discount_rate",
    y="cart_value",
    trendline="ols",
    title="Discount vs Cart Value"
)

## Heatmap
pivot = df.pivot_table(
    values="total_orders",
    index="month",
    columns="category",
    aggfunc="sum"
)

heatmap_fig = px.imshow(pivot, title="Orders Heatmap")

## Pie Chart
pie_data = df.groupby("payment_method")["total_orders"].sum().reset_index()

pie_fig = px.pie(
    pie_data,
    names="payment_method",
    values="total_orders",
    hole=0.5,
    title="Payment Method Share"
)

## Dashboard layout
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(line_fig, use_container_width=True)
    st.markdown("**Insights:** Orders fluctuate across months.")

with col2:
    st.plotly_chart(bar_fig, use_container_width=True)
    st.markdown("**Insights:** Some categories dominate cart value.")

col3, col4 = st.columns(2)

with col3:
    st.plotly_chart(hist_fig, use_container_width=True)
    st.markdown("**Insights:** Most carts fall in mid-range values.")

with col4:
    st.plotly_chart(scatter_fig, use_container_width=True)
    st.markdown("**Insights:** Discount shows relationship with cart value.")

col5, col6 = st.columns(2)

with col5:
    st.plotly_chart(heatmap_fig, use_container_width=True)
    st.markdown("**Insights:** Seasonal category trends visible.")

with col6:
    st.plotly_chart(pie_fig, use_container_width=True)
    st.markdown("**Insights:** Payment method distribution varies.")
