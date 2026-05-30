import streamlit as st
import pandas as pd
import requests
import plotly.express as px
import time

st.set_page_config(page_title="Store Intelligence System Operations Hub", layout="wide")
st.title("Live Store Analytical Operational Footprints Dashboard")

API_UPSTREAM_ENDPOINT = "http://localhost:8000/api/v1/analytics/occupancy"

def extract_metrics():
    try:
        response = requests.get(API_UPSTREAM_ENDPOINT)
        if response.status_code == 200:
            return pd.DataFrame(response.json())
    except Exception:
        return pd.DataFrame()
    return pd.DataFrame()

metric_placeholder = st.empty()

while True:
    dataframe = extract_metrics()
    
    if not dataframe.empty:
        dataframe['timestamp'] = pd.to_datetime(dataframe['timestamp'])
        current_occupancy = dataframe.iloc[0]['occupancy_count']
        active_camera_id = dataframe.iloc[0]['camera_id']
        
        with metric_placeholder.container():
            col1, col2 = st.columns(2)
            col1.metric(label=f"Active Live Occupancy ({active_camera_id})", value=int(current_occupancy))
            col2.metric(label="System Reporting Ingest Frame Sinks", value=len(dataframe))
            
            st.subheader("Temporal Store Footprint Variations Over Dynamic Windows")
            fig = px.line(dataframe, x='timestamp', y='occupancy_count', color='camera_id', markers=True)
            st.plotly_chart(fig, use_container_width=True)
            
            st.subheader("Historical Batch Tracking Telemetry Raw Data Matrix Views")
            st.dataframe(dataframe, use_container_width=True)
            
    time.sleep(2)