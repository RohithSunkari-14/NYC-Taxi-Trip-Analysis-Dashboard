import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------------
# PAGE CONFIG
# ----------------------------------
st.set_page_config(
    page_title="NYC Taxi Trip Analysis Dashboard",
    page_icon="🚕",
    layout="wide"
)

# ----------------------------------
# LOAD DATA
# ----------------------------------
@st.cache_data
def load_data():
    return pd.read_csv("cleaned_taxi_data_For_AdvStats_Analysis.csv")

df = load_data()

# ----------------------------------
# SIDEBAR
# ----------------------------------
st.sidebar.title("🚕 Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "Project Overview",
        "Dataset Overview",
        "EDA Analysis",
        "Statistical Analysis",
        "Business Insights"
    ]
)

# ----------------------------------
# TITLE
# ----------------------------------
st.title("🚕 NYC Taxi Trip Analysis Dashboard")

st.markdown(
    """
    This dashboard presents Exploratory Data Analysis
    and Advanced Statistical Analysis of NYC Taxi Trips.
    """
)

# ----------------------------------
# KPI SECTION
# ----------------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Trips", f"{len(df):,}")
col2.metric("Total Features", df.shape[1])
col3.metric("Average Fare", f"${df['fare_amount'].mean():.2f}")
col4.metric("Average Distance", f"{df['trip_distance'].mean():.2f} mi")

st.divider()

# ==================================
# PROJECT OVERVIEW
# ==================================
if page == "Project Overview":

    st.header("📌 Project Overview")

    st.markdown("""
    ### Objective

    The objective of this project is to analyze NYC Taxi Trip data to understand:

    - Travel patterns
    - Fare trends
    - Trip duration
    - Passenger behavior
    - Statistical characteristics of taxi trips

    This project combines Exploratory Data Analysis and Advanced Statistical Analysis
    to derive meaningful business insights.
    """)

    st.subheader("Dataset Information")

    st.write(f"**Number of Records:** {len(df):,}")
    st.write(f"**Number of Features:** {df.shape[1]}")

# ==================================
# DATASET OVERVIEW
# ==================================
elif page == "Dataset Overview":

    st.header("📁 Dataset Overview")

    st.subheader("Dataset Preview")
    st.dataframe(df.head(20))

    st.subheader("Dataset Shape")

    st.write(f"Rows: {df.shape[0]}")
    st.write(f"Columns: {df.shape[1]}")

    st.subheader("Missing Values")

    missing_df = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum()
    })

    st.dataframe(missing_df)

# ==================================
# EDA ANALYSIS
# ==================================
elif page == "EDA Analysis":

    st.header("📊 Exploratory Data Analysis")

    st.subheader("Fare Amount Distribution")

    fig1 = px.histogram(
        df,
        x="fare_amount",
        nbins=50,
        title="Distribution of Fare Amount"
    )

    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("Trip Distance Distribution")

    fig2 = px.histogram(
        df,
        x="trip_distance",
        nbins=50,
        title="Distribution of Trip Distance"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Passenger Count Analysis")

    passenger_counts = (
        df["passenger_count"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    passenger_counts.columns = [
        "Passenger Count",
        "Trips"
    ]

    fig3 = px.bar(
        passenger_counts,
        x="Passenger Count",
        y="Trips",
        title="Trips by Passenger Count"
    )

    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Trips by Pickup Hour")

    hourly_trips = (
        df.groupby("pickup_hour")
        .size()
        .reset_index(name="Trips")
    )

    fig4 = px.line(
        hourly_trips,
        x="pickup_hour",
        y="Trips",
        markers=True,
        title="Trips by Hour"
    )

    st.plotly_chart(fig4, use_container_width=True)

# ==================================
# STATISTICAL ANALYSIS
# ==================================
elif page == "Statistical Analysis":

    st.header("📈 Statistical Analysis")

    stats_df = pd.DataFrame({
        "Metric": [
            "Mean",
            "Median",
            "Standard Deviation",
            "Minimum",
            "Maximum"
        ],
        "Fare Amount": [
            round(df["fare_amount"].mean(),2),
            round(df["fare_amount"].median(),2),
            round(df["fare_amount"].std(),2),
            round(df["fare_amount"].min(),2),
            round(df["fare_amount"].max(),2)
        ],
        "Trip Distance": [
            round(df["trip_distance"].mean(),2),
            round(df["trip_distance"].median(),2),
            round(df["trip_distance"].std(),2),
            round(df["trip_distance"].min(),2),
            round(df["trip_distance"].max(),2)
        ],
        "Trip Duration": [
            round(df["trip_duration"].mean(),2),
            round(df["trip_duration"].median(),2),
            round(df["trip_duration"].std(),2),
            round(df["trip_duration"].min(),2),
            round(df["trip_duration"].max(),2)
        ]
    })

    st.dataframe(stats_df, use_container_width=True)

# ==================================
# BUSINESS INSIGHTS
# ==================================
elif page == "Business Insights":

    st.header("💡 Business Insights")

    st.success("""
    1. Most taxi trips are short-distance trips.

    2. Fare amount generally increases with trip distance.

    3. Peak demand occurs during specific pickup hours.

    4. Passenger count is concentrated around single-passenger trips.

    5. Trip duration directly impacts fare generation.

    6. Statistical analysis helps understand variability
       in fare amount, trip distance and trip duration.
    """)