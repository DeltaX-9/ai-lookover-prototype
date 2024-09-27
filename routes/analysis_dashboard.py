import random
import time
import streamlit as st
# Set page config
st.set_page_config(layout="wide", page_title="Cyber Incident Feed", page_icon="🛡️", initial_sidebar_state="collapsed")
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import altair as alt
from datetime import datetime, timedelta
from streamlit_theme import st_theme
import numpy as np
from routes.component.analysis_1 import analysis1
from routes.component.header import render_header


## Get Streamlit Theme
theme = st_theme()
if theme:
    current_theme = theme.get("base", "dark")  # Default to "light" if "base" key is not found
else:
    current_theme = "dark"  # Fallback to "light" if theme is None

bg_color = ""
color_scheme = {
    "dark_card_bg": "#000",
    "dark_text": "#000",
    "dark_text_opposite": "#F5F5F5",
    "dark_border": "#2b2b2b",
    "dark_bg_selected": "#F5F5F5",
    "light_card_bg": "#fff",
    "light_text": "#fff",
    "light_border": "#f0f0f0",
    "light_bg_selected": "#d4d4d4"
}
if current_theme == "light":
    bg_color = "#f0f2f6"    
    text_color = "#000000"
    tab_selected_bg_color = "#d4d4d4"
else:
    bg_color = "#1e2130"
    text_color = "#ffffff"
    tab_selected_bg_color = "#2d324d"

# Custom CSS (with subtle card styling)
# Add the necessary CSS styles
st.markdown(f"""
<style>
    a.header-link {{
        color: {color_scheme[f'{current_theme}_text_opposite']};
        text-decoration: none;
        margin: 0 5px;
        padding: 5px 10px;
        border-radius: 5px;
        transition: background-color 0.3s ease, color 0.3s ease;
        background-color: transparent;
        border-right: 1px solid {color_scheme[f'{current_theme}_border']};
        border-left: 1px solid {color_scheme[f'{current_theme}_border']};
    }}

    a.header-link:hover {{
        color: {color_scheme[f'{current_theme}_text']};
        background-color: {color_scheme[f'{current_theme}_bg_selected']};
    }}

    .stTabs [data-baseweb="tab-list"] {{
        gap: 2px;
    }}
    .stTabs [data-baseweb="tab"] {{
        background-color: #000;
        border: 1px solid {color_scheme[f'{current_theme}_border']};;
        border-radius: 4px 4px 0px 0px;
        padding: 10px 20px;
        color: #ffffff;
    }}
    .stTabs [aria-selected="true"] {{
    background-color: #F5F5F5;
        color: #000;
    }}
    .custom-metric {{
        background-color: #000;
        border: 1px solid #fff;
        padding: 15px;
        border-radius: 5px;
        text-align: center;
    }}
    .incident-card {{
        background-color: {color_scheme[f'{current_theme}_card_bg']};
        border: 1px solid {color_scheme[f'{current_theme}_border']};
        padding: 15px;
        border-radius: 10px;
        margin-bottom: 10px;
    }}
    .incident-card h4 {{
        margin-top: 0;
    }}
    .high-severity {{
        border-left: 4px solid #ff4b4b;
    }}
    .medium-severity {{
        border-left: 4px solid #ffa600;
    }}
    .low-severity {{
        border-left: 4px solid #2ec27e;
    }}
</style>
""", unsafe_allow_html=True)




# # Define the header HTML
# header_html = f"""
# <div style="background-color:{color_scheme[f'{current_theme}_card_bg']}; padding:10px; border-radius:10px; border-bottom: 1px solid {color_scheme[f'{current_theme}_border']};">
#     <nav class="header-nav" style="display:flex;justify-content:left;">
#         <a href="/" style="margin-left: -5px" class="header-link" target="_self">News Feed</a>
#         <a href="/search_page" class="header-link" target="_self">Search Engine</a>
#         <a href="https://map.cybernews.wiki/" class="header-link">RealTime Cyber Map</a>
#         <a href="/scrapper_page" class="header-link" target="_self">Scrappers</a>
#         <a href="/scrapper_page" class="header-link" target="_self">Data Extraction</a>
#         <a href="/scrapper_page" class="header-link" target="_self">Report Generation</a>
#     </nav>
# </div>
# """

# # Display the header
# st.markdown(header_html, unsafe_allow_html=True)

render_header("Analysis Dashboard")


# Constants
WINDOW_SIZE = 20  # Number of data points to display
UPDATE_INTERVAL = 1  # Time between updates in seconds



# Helper function for date generation
def random_dates(start, end, n):
    date_range = (end - start).days
    return [start + timedelta(days=i) for i in range(n)]

# Generate dummy data
incident_types = ['Malware', 'Phishing', 'DDoS', 'Data Breach', 'Ransomware']
affected_sectors = ['Government', 'Finance', 'Healthcare', 'Education', 'Critical Infrastructure']
geographic_distribution = ['New Delhi', 'Mumbai', 'Bengaluru', 'Chennai', 'Hyderabad']
severities = ['High', 'Medium', 'Low']

start_date = datetime(2023, 1, 1)
end_date = datetime(2023, 12, 31)

# Generate dummy data for the line chart
dates = random_dates(start_date, end_date, 180)
incidents = [pd.Series(pd.date_range(start_date, end_date, freq='D')).map(lambda x: int(100 * (1 + 0.5 * (x.dayofyear / 365) + 0.1 * x.dayofweek))) for _ in range(5)]

# Main title

st.title("Dashboard")
st.write("\n\n")
tab_names = ["Overview", "Analytics", "Notifications"]
tabs = st.tabs(tab_names)

# Add content to each tab
with tabs[0]:
    st.header("Overview")
    st.markdown("<b>Real-time updates on Cyber Incidents affecting India's critical infrastructure.</b>", unsafe_allow_html=True)
    analysis1()

    # Add overview content here
with tabs[1]:
    st.header("Analytics")
    st.markdown("<b>Real-time updates on Cyber Incidents affecting India's critical infrastructure.</b>", unsafe_allow_html=True)
    ## NEW FUNCTION

    # Add analytics content here
with tabs[2]:
    st.header("Notifications")
    st.markdown("<b>Real-time updates on Cyber Incidents affecting India's critical infrastructure.</b>", unsafe_allow_html=True)

# Metrics

st.write("\n\n")
