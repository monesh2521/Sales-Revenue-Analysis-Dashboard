import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Sales & Revenue Analysis", page_icon="📊", layout="wide")
ROOT = Path(__file__).parent
DATA = ROOT / "data" / "sales_data.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA, parse_dates=["Order Date"])
    return df

df = load_data()
st.title("📊 Sales & Revenue Analysis Dashboard")
st.caption("Interactive business dashboard | Sample dataset | Currency: INR (₹)")

with st.sidebar:
    st.header("Dashboard Filters")
    min_date, max_date = df["Order Date"].min().date(), df["Order Date"].max().date()
    date_range = st.date_input("Order date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    regions = st.multiselect("Region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
    categories = st.multiselect("Category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique()))
    segments = st.multiselect("Customer segment", sorted(df["Segment"].unique()), default=sorted(df["Segment"].unique()))

filtered = df.copy()
if isinstance(date_range, tuple) and len(date_range) == 2:
    filtered = filtered[(filtered["Order Date"].dt.date >= date_range[0]) & (filtered["Order Date"].dt.date <= date_range[1])]
filtered = filtered[filtered["Region"].isin(regions) & filtered["Category"].isin(categories) & filtered["Segment"].isin(segments)]

if filtered.empty:
    st.warning("No records match the selected filters. Change one or more filters.")
    st.stop()

total_sales = filtered["Sales"].sum()
total_profit = filtered["Profit"].sum()
orders = filtered["Order ID"].nunique()
units = filtered["Quantity"].sum()
avg_order = total_sales / orders if orders else 0
margin = (total_profit / total_sales * 100) if total_sales else 0

c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("Total Revenue", f"₹{total_sales:,.0f}")
c2.metric("Total Profit", f"₹{total_profit:,.0f}")
c3.metric("Orders", f"{orders:,}")
c4.metric("Units Sold", f"{units:,}")
c5.metric("Profit Margin", f"{margin:.1f}%")

st.divider()
left,right = st.columns(2)
with left:
    monthly = filtered.assign(Month=filtered["Order Date"].dt.to_period("M").dt.to_timestamp()).groupby("Month",as_index=False)["Sales"].sum()
    fig = px.line(monthly, x="Month", y="Sales", markers=True, title="Monthly Revenue Trend",
                  labels={"Sales":"Revenue (₹)","Month":"Month"})
    fig.update_layout( yaxis_tickprefix="₹", hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)
with right:
    category = filtered.groupby("Category",as_index=False)["Sales"].sum().sort_values("Sales",ascending=False)
    fig = px.pie(category, names="Category", values="Sales", hole=.48, title="Revenue by Category")
    st.plotly_chart(fig, use_container_width=True)

left,right = st.columns(2)
with left:
    top = filtered.groupby("Product",as_index=False)["Sales"].sum().nlargest(10,"Sales").sort_values("Sales")
    fig = px.bar(top, x="Sales", y="Product", orientation="h", title="Top 10 Products by Revenue",
                 labels={"Sales":"Revenue (₹)"})
    fig.update_layout(xaxis_tickprefix="₹")
    st.plotly_chart(fig, use_container_width=True)
with right:
    region = filtered.groupby("Region",as_index=False)["Sales"].sum().sort_values("Sales",ascending=False)
    fig = px.bar(region, x="Region", y="Sales", color="Region", title="Revenue by Region",
                 labels={"Sales":"Revenue (₹)"})
    fig.update_layout(yaxis_tickprefix="₹", showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Detailed Sales Records")
st.dataframe(filtered.sort_values("Order Date",ascending=False), use_container_width=True, hide_index=True)
st.download_button("⬇️ Download filtered data as CSV",
                   data=filtered.to_csv(index=False).encode("utf-8"),
                   file_name="filtered_sales_data.csv", mime="text/csv")
st.caption("Note: This is a practice dataset generated for the project. Replace it with approved real data if required.")
