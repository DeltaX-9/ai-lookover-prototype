# import streamlit as st
# import pandas as pd
# import plotly.graph_objects as go
# from datetime import datetime, timedelta

# # Set page config
# st.set_page_config(layout="wide", page_title="Cyber Incident Feed", page_icon="🛡️")

# # Custom CSS
# st.markdown("""
# <style>
#     .stApp {
#         background-color: #0e1117;
#         color: #ffffff;
#     }
#     .css-1d391kg {
#         background-color: #1e2130;
#     }
    # .stTabs [data-baseweb="tab-list"] {
    #     gap: 2px;
    # }
    # .stTabs [data-baseweb="tab"] {
    #     background-color: #1e2130;
    #     border-radius: 4px 4px 0px 0px;
    #     padding: 10px 20px;
    #     color: #ffffff;
    # }
    # .stTabs [aria-selected="true"] {
    #     background-color: #0e1117;
    # }
#     .custom-metric {
#         background-color: #1e2130;
#         padding: 15px;
#         border-radius: 5px;
#         text-align: center;
#     }
#     .incident-card {
#         background-color: #1e2130;
#         padding: 15px;
#         border-radius: 5px;
#         margin-bottom: 10px;
#     }
#     .high-severity {
#         color: #ff4b4b;
#     }
#     .medium-severity {
#         color: #ffa600;
#     }
#     .low-severity {
#         color: #2ec27e;
#     }
# </style>
# """, unsafe_allow_html=True)

# # Helper function for date generation
# def random_dates(start, end, n):
#     date_range = (end - start).days
#     return [start + timedelta(days=i) for i in range(n)]

# # Generate dummy data
# incident_types = ['Malware', 'Phishing', 'DDoS', 'Data Breach', 'Ransomware']
# affected_sectors = ['Government', 'Finance', 'Healthcare', 'Education', 'Critical Infrastructure']
# geographic_distribution = ['New Delhi', 'Mumbai', 'Bengaluru', 'Chennai', 'Hyderabad']
# severities = ['High', 'Medium', 'Low']

# start_date = datetime(2023, 1, 1)
# end_date = datetime(2023, 12, 31)

# # Generate dummy data for the line chart
# dates = random_dates(start_date, end_date, 180)
# incidents = [pd.Series(pd.date_range(start_date, end_date, freq='D')).map(lambda x: int(100 * (1 + 0.5 * (x.dayofyear / 365) + 0.1 * x.dayofweek))) for _ in range(5)]

# # Main title
# st.title("Cyber Incident Feed")
# st.markdown("Real-time updates on cyber incidents affecting India's critical infrastructure.")

# # Metrics
# col1, col2, col3, col4 = st.columns(4)
# col1.markdown('<div class="custom-metric"><h3>Total Incidents</h3><h2>1,234</h2></div>', unsafe_allow_html=True)
# col2.markdown('<div class="custom-metric"><h3>High Severity</h3><h2 class="high-severity">123</h2></div>', unsafe_allow_html=True)
# col3.markdown('<div class="custom-metric"><h3>Medium Severity</h3><h2 class="medium-severity">456</h2></div>', unsafe_allow_html=True)
# col4.markdown('<div class="custom-metric"><h3>Low Severity</h3><h2 class="low-severity">655</h2></div>', unsafe_allow_html=True)

# # Line chart
# st.subheader("Incident Trends")
# fig = go.Figure()
# for i, incident_type in enumerate(incident_types):
#     fig.add_trace(go.Scatter(x=dates, y=incidents[i], mode='lines', name=incident_type))
# fig.update_layout(
#     plot_bgcolor='rgba(0,0,0,0)',
#     paper_bgcolor='rgba(0,0,0,0)',
#     font_color='white',
#     height=300,
#     margin=dict(l=0, r=0, t=0, b=0)
# )
# st.plotly_chart(fig, use_container_width=True)

# # Tabs for different views
# tab1, tab2, tab3 = st.tabs(["Incident Types", "Affected Sectors", "Geographic Distribution"])

# with tab1:
#     col1, col2 = st.columns(2)
#     with col1:
#         st.markdown("### Incident Types")
#         for incident, count in zip(incident_types, [1200, 1000, 800, 600, 450]):
#             st.markdown(f"{incident}: {count}")
#     with col2:
#         # Pie chart for Incident Types
#         fig = go.Figure(data=[go.Pie(labels=incident_types, values=[1200, 1000, 800, 600, 450], hole=.3)])
#         fig.update_layout(
#             plot_bgcolor='rgba(0,0,0,0)',
#             paper_bgcolor='rgba(0,0,0,0)',
#             font_color='white',
#             height=300,
#             margin=dict(l=0, r=0, t=0, b=0)
#         )
#         st.plotly_chart(fig, use_container_width=True)

# with tab2:
#     col1, col2 = st.columns(2)
#     with col1:
#         st.markdown("### Affected Sectors")
#         for sector, count in zip(affected_sectors, [1500, 1200, 1000, 800, 650]):
#             st.markdown(f"{sector}: {count}")
#     with col2:
#         # Bar chart for Affected Sectors
#         fig = go.Figure(data=[go.Bar(x=affected_sectors, y=[1500, 1200, 1000, 800, 650])])
#         fig.update_layout(
#             plot_bgcolor='rgba(0,0,0,0)',
#             paper_bgcolor='rgba(0,0,0,0)',
#             font_color='white',
#             height=300,
#             margin=dict(l=0, r=0, t=0, b=0)
#         )
#         st.plotly_chart(fig, use_container_width=True)

# with tab3:
#     col1, col2 = st.columns(2)
#     with col1:
#         st.markdown("### Geographic Distribution")
#         for city, count in zip(geographic_distribution, [1200, 1000, 900, 800, 650]):
#             st.markdown(f"{city}: {count}")
#     with col2:
#         # Choropleth map for Geographic Distribution (simplified)
#         st.markdown("Map visualization would go here")

# # Recent Incidents and Alerts
# col1, col2 = st.columns(2)

# with col1:
#     st.subheader("Recent Incidents")
#     incidents = [
#         {"type": "Ransomware Attack", "sector": "Government Sector", "time": "2h ago"},
#         {"type": "Phishing Campaign", "sector": "Finance Sector", "time": "4h ago"},
#         {"type": "DDoS Attack Mitigated", "sector": "Critical Infrastructure", "time": "8h ago"},
#         {"type": "Data Breach Detected", "sector": "Healthcare Sector", "time": "12h ago"}
#     ]
#     for incident in incidents:
#         st.markdown(f"""
#         <div class="incident-card">
#             <h4>{incident['type']}</h4>
#             <p>Affected: {incident['sector']}</p>
#             <p><small>{incident['time']}</small></p>
#         </div>
#         """, unsafe_allow_html=True)

# with col2:
#     st.subheader("Alerts")
#     alerts = [
#         {"name": "John Doe", "message": "Ransomware attack detected in the government sector.", "time": "2h ago"},
#         {"name": "Sarah Miller", "message": "Phishing campaign targeting the finance sector.", "time": "4h ago"},
#         {"name": "Michael Kumar", "message": "DDoS attack on critical infrastructure mitigated.", "time": "8h ago"},
#         {"name": "Lisa Rao", "message": "Data breach detected in the healthcare sector.", "time": "12h ago"}
#     ]
#     for alert in alerts:
#         st.markdown(f"""
#         <div class="incident-card">
#             <h4>{alert['name']}</h4>
#             <p>{alert['message']}</p>
#             <p><small>{alert['time']}</small></p>
#         </div>
#         """, unsafe_allow_html=True)

# # Trending and Critical Incidents
# col1, col2 = st.columns(2)

# with col1:
#     st.subheader("Trending Incidents")
#     trending = [
#         {"title": "Ransomware Attack on Power Grid", "description": "Critical infrastructure targeted, disrupting power supply in several states."},
#         {"title": "Surge in Phishing Attacks", "description": "Cybercriminals targeting government and financial institutions."},
#         {"title": "Malware Outbreak in IT Sector", "description": "Widespread infection affecting software development firms."}
#     ]
#     for incident in trending:
#         st.markdown(f"""
#         <div class="incident-card">
#             <h4>{incident['title']}</h4>
#             <p>{incident['description']}</p>
#         </div>
#         """, unsafe_allow_html=True)

# with col2:
#     st.subheader("Critical Incidents")
#     critical = [
#         {"title": "Suspected State-Sponsored Cyber Attack", "description": "Critical government systems targeted, sensitive data compromised."},
#         {"title": "Power Grid Disruption", "description": "Widespread blackout affecting multiple states, suspected cyber attack."},
#         {"title": "Data Center Breach", "description": "Sensitive government and financial data stolen, investigation ongoing."}
#     ]
#     for incident in critical:
#         st.markdown(f"""
#         <div class="incident-card high-severity">
#             <h4>{incident['title']}</h4>
#             <p>{incident['description']}</p>
#         </div>
#         """, unsafe_allow_html=True)

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta
from streamlit_theme import st_theme
# Set page config
st.set_page_config(layout="wide", page_title="Cyber Incident Feed", page_icon="🛡️")

## Get Streamlit Theme
current_theme = st_theme()["base"]
print(current_theme)
bg_color = ""
if current_theme == "light":
    bg_color = "#f0f2f6"    
    text_color = "#000000"
    tab_selected_bg_color = "#d4d4d4"
else:
    print("Dark Theme")
    bg_color = "#1e2130"
    text_color = "#ffffff"
    tab_selected_bg_color = "#2d324d"
# Custom CSS (with subtle card styling)
st.markdown(f"""
<style>
    .stTabs [data-baseweb="tab-list"] {{
        gap: 2px;
    }}
    .stTabs [data-baseweb="tab"] {{
        background-color: {bg_color};
        border-radius: 4px 4px 0px 0px;
        padding: 10px 20px;
        color: {text_color};
    }}
    .stTabs [aria-selected="true"] {{
        background-color: {tab_selected_bg_color};
    }}
    .custom-metric {{
        background-color: rgba(128, 128, 128, 0.1);
        border: 1px solid rgba(128, 128, 128, 0.2);
        padding: 15px;
        border-radius: 5px;
        text-align: center;
    }}
    .incident-card {{
        background-color: rgba(128, 128, 128, 0.1);
        border: 1px solid rgba(128, 128, 128, 0.2);
        padding: 15px;
        border-radius: 5px;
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
st.title("Cyber Incident Feed")
st.markdown("Real-time updates on cyber incidents affecting India's critical infrastructure.")

# Metrics
col1, col2, col3, col4 = st.columns(4)
col1.markdown('<div class="custom-metric"><h3>Total Incidents</h3><h2>1,234</h2></div>', unsafe_allow_html=True)
col2.markdown('<div class="custom-metric high-severity"><h3>High Severity</h3><h2>123</h2></div>', unsafe_allow_html=True)
col3.markdown('<div class="custom-metric medium-severity"><h3>Medium Severity</h3><h2>456</h2></div>', unsafe_allow_html=True)
col4.markdown('<div class="custom-metric low-severity"><h3>Low Severity</h3><h2>655</h2></div>', unsafe_allow_html=True)

# Line chart
st.subheader("Incident Trends")
fig = go.Figure()
for i, incident_type in enumerate(incident_types):
    fig.add_trace(go.Scatter(x=dates, y=incidents[i], mode='lines', name=incident_type))
fig.update_layout(
    height=300,
    margin=dict(l=0, r=0, t=0, b=0)
)
st.plotly_chart(fig, use_container_width=True, theme="streamlit")

# Tabs for different views
tab1, tab2, tab3 = st.tabs(["Incident Types", "Affected Sectors", "Geographic Distribution"])

with tab1:
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Incident Types")
        for incident, count in zip(incident_types, [1200, 1000, 800, 600, 450]):
            st.markdown(f'<div class="incident-card"><h4>{incident}</h4><p>{count}</p></div>', unsafe_allow_html=True)
    with col2:
        # Pie chart for Incident Types
        fig = go.Figure(data=[go.Pie(labels=incident_types, values=[1200, 1000, 800, 600, 450], hole=.3)])
        fig.update_layout(
            height=300,
            margin=dict(l=0, r=0, t=0, b=0)
        )
        st.plotly_chart(fig, use_container_width=True, theme="streamlit")

with tab2:
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Affected Sectors")
        for sector, count in zip(affected_sectors, [1500, 1200, 1000, 800, 650]):
            st.markdown(f'<div class="incident-card"><h4>{sector}</h4><p>{count}</p></div>', unsafe_allow_html=True)
    with col2:
        # Bar chart for Affected Sectors
        fig = go.Figure(data=[go.Bar(x=affected_sectors, y=[1500, 1200, 1000, 800, 650])])
        fig.update_layout(
            height=300,
            margin=dict(l=0, r=0, t=0, b=0)
        )
        st.plotly_chart(fig, use_container_width=True, theme="streamlit")

with tab3:
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Geographic Distribution")
        for city, count in zip(geographic_distribution, [1200, 1000, 900, 800, 650]):
            st.markdown(f'<div class="incident-card"><h4>{city}</h4><p>{count}</p></div>', unsafe_allow_html=True)
    with col2:
        # Choropleth map for Geographic Distribution (simplified)
        st.markdown("Map visualization would go here")

# Recent Incidents and Alerts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Recent Incidents")
    incidents = [
        {"type": "Ransomware Attack", "sector": "Government Sector", "time": "2h ago", "severity": "high"},
        {"type": "Phishing Campaign", "sector": "Finance Sector", "time": "4h ago", "severity": "medium"},
        {"type": "DDoS Attack Mitigated", "sector": "Critical Infrastructure", "time": "8h ago", "severity": "low"},
        {"type": "Data Breach Detected", "sector": "Healthcare Sector", "time": "12h ago", "severity": "high"}
    ]
    for incident in incidents:
        st.markdown(f"""
        <div class="incident-card {incident['severity']}-severity">
            <h4>{incident['type']}</h4>
            <p>Affected: {incident['sector']}</p>
            <p><small>{incident['time']}</small></p>
        </div>
        """, unsafe_allow_html=True)

with col2:
    st.subheader("Alerts")
    alerts = [
        {"name": "John Doe", "message": "Ransomware attack detected in the government sector.", "time": "2h ago"},
        {"name": "Sarah Miller", "message": "Phishing campaign targeting the finance sector.", "time": "4h ago"},
        {"name": "Michael Kumar", "message": "DDoS attack on critical infrastructure mitigated.", "time": "8h ago"},
        {"name": "Lisa Rao", "message": "Data breach detected in the healthcare sector.", "time": "12h ago"}
    ]
    for alert in alerts:
        st.markdown(f"""
        <div class="incident-card">
            <h4>{alert['name']}</h4>
            <p>{alert['message']}</p>
            <p><small>{alert['time']}</small></p>
        </div>
        """, unsafe_allow_html=True)

# Trending and Critical Incidents
col1, col2 = st.columns(2)

with col1:
    st.subheader("Trending Incidents")
    trending = [
        {"title": "Ransomware Attack on Power Grid", "description": "Critical infrastructure targeted, disrupting power supply in several states."},
        {"title": "Surge in Phishing Attacks", "description": "Cybercriminals targeting government and financial institutions."},
        {"title": "Malware Outbreak in IT Sector", "description": "Widespread infection affecting software development firms."}
    ]
    for incident in trending:
        st.markdown(f"""
        <div class="incident-card">
            <h4>{incident['title']}</h4>
            <p>{incident['description']}</p>
        </div>
        """, unsafe_allow_html=True)

with col2:
    st.subheader("Critical Incidents")
    critical = [
        {"title": "Suspected State-Sponsored Cyber Attack", "description": "Critical government systems targeted, sensitive data compromised."},
        {"title": "Power Grid Disruption", "description": "Widespread blackout affecting multiple states, suspected cyber attack."},
        {"title": "Data Center Breach", "description": "Sensitive government and financial data stolen, investigation ongoing."}
    ]
    for incident in critical:
        st.markdown(f"""
        <div class="incident-card high-severity">
            <h4>{incident['title']}</h4>
            <p>{incident['description']}</p>
        </div>
        """, unsafe_allow_html=True)