import random
import time
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import altair as alt
from datetime import datetime, timedelta
from streamlit_theme import st_theme
from routes.component.news_card import render_news_card
import numpy as np

# # Set page config
# st.set_page_config(layout="wide", page_title="Cyber Incident Feed", page_icon="🛡️")

def analysis1(analysis_overview_data):

    ## Get Streamlit Theme
    current_theme = "dark"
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
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0" />
    <style>
        a.header-link {{
            color: {color_scheme[f'{current_theme}_text_opposite']};
            text-decoration: none;
            margin: 0 5px;
            padding: 5px 10px;
            border-radius: 5px;
            transition: background-color 0.3s ease, color 0.3s ease;
            background-color: transparent;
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
            transition: background-color 0.4s ease;
        }}
        .incident-card h4 {{
            margin-top: 0;
        }}
        .incident-card:hover {{
            background-color: #f5f5f5;
            color: #000;

        }}
        .incident-card:hover h4 {{
            color: #000;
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
        
        .hover-effect {{
            padding: 10px;
            border: 1px solid transparent; /* Optional: Add border */
            transition: background-color 0.3s;
            border-radius: 10px;
            cursor: pointer;
        }}
        
        .hover-effect:hover {{
            background-color: white; /* Background color on hover */
            border-radius: 10px;
            color: {color_scheme[f'{current_theme}_text']};

        }}

        .incident-card-meter {{
            background-color: {color_scheme[f'{current_theme}_card_bg']};
            border: 1px solid {color_scheme[f'{current_theme}_border']};
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 10px;
        }}
        
    </style>
    """, unsafe_allow_html=True)
    # Cards for key metrics    
    col1, col2, col3, col4 = st.columns(4)
    col1.markdown(f'''<div class="incident-card-meter">   <h4>Total Incidents  </h4>   <h2>{analysis_overview_data["total_incidents"]}</h2>   <p> +{round((analysis_overview_data["total_incidents"] / (analysis_overview_data["last_month_total_incidents"] / 100)) - 100, 2)}% from last month</p> </div> ''', unsafe_allow_html=True)
    col2.markdown(f'''<div class="incident-card-meter">   <h4>Total Vulnerabilities</h4>   <h2>{analysis_overview_data["total_vulnerabilities"]}</h2>   <p>+{round((analysis_overview_data["total_vulnerabilities"] / (analysis_overview_data["last_month_total_vulnerabilities"] / 100)) - 100, 2)}% from last month</p> </div> ''', unsafe_allow_html=True)
    col3.markdown(f'''<div class="incident-card-meter">   <h4>Total Ransomware</h4>   <h2>{analysis_overview_data["total_ransomware"]}</h2>   <p>+{round((analysis_overview_data["total_ransomware"] / (analysis_overview_data["last_month_total_ransomware"] / 100)) - 100, 2)}% from last month</p> </div> ''', unsafe_allow_html=True)
    col4.markdown(f'''<div class="incident-card-meter">   <h4>Total Data Breach</h4>   <h2>{analysis_overview_data["total_data_breach"]}</h2>   <p>+{round((analysis_overview_data["total_data_breach"] / (analysis_overview_data["last_month_total_data_breach"] / 100)) - 100, 2)}% from last month</p> </div> ''', unsafe_allow_html=True)

    st.markdown("---") 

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
    
        # Constants
    WINDOW_SIZE = 20  # Number of data points to display
    UPDATE_INTERVAL = 1  # Time between updates in seconds

    # Generate dummy data for the line chart
    dates = random_dates(start_date, end_date, 180)

    # Initialize data
    def initialize_data():
        now = datetime.now()
        dates = [now - timedelta(seconds=i*UPDATE_INTERVAL) for i in range(WINDOW_SIZE-1, -1, -1)]
        data = {incident: np.random.randint(0, 100, WINDOW_SIZE) for incident in incident_types}
        df = pd.DataFrame(data, index=dates)
        return df

    # Function to update data
    def update_data(df):
        new_date = df.index[-1] + timedelta(seconds=UPDATE_INTERVAL)
        new_data = {incident: [np.random.randint(0, 100)] for incident in incident_types}
        new_df = pd.DataFrame(new_data, index=[new_date])
        updated_df = pd.concat([df, new_df]).iloc[-WINDOW_SIZE:]  # Keep only the last WINDOW_SIZE rows
        return updated_df

    # Create the line chart
    def create_line_chart(df):
        incidents = [pd.Series(pd.date_range(start_date, end_date, freq='D')).map(lambda x: int(100 * (1 + 0.5 * (x.dayofyear / 365) + 0.1 * x.dayofweek))) for _ in range(5)]

        with st.container(border=True):            
            fig = make_subplots(rows=1, cols=1)
            for incident in incident_types:
                fig.add_trace(
                    go.Scatter(x=df.index, y=df[incident], mode='lines', name=incident),
                    row=1, col=1
                )
            fig.update_layout(
                title='Real-time Incident Trends',
                xaxis_title='Time',
                yaxis_title='Number of Incidents',
                height=400,
                margin=dict(l=0, r=0, t=40, b=0)
            )
            # Set fixed range for y-axis
            fig.update_yaxes(range=[0, 100])
            # Set fixed range for x-axis (last WINDOW_SIZE * UPDATE_INTERVAL seconds)
            x_range = [df.index[0], df.index[-1]]
            fig.update_xaxes(range=x_range)
            return fig


    # Live Chart
    if 'data' not in st.session_state:
        st.session_state.data = initialize_data()

    # Create and display the initial chart
    chart_placeholder = st.empty()
    fig = create_line_chart(st.session_state.data)
    chart = chart_placeholder.plotly_chart(fig, use_container_width=True, theme="streamlit")
    
    st.markdown("---") 
    col1, col2, col3 = st.columns([3,2,1])
    
    with col1:
        categories = [datetime(2023, month, 1).strftime('%B') for month in range(1, len(analysis_overview_data["monthly_incident_distribution"])+1)]
        values = analysis_overview_data["monthly_incident_distribution"]

        # Create the bar graph using Plotly
        fig = go.Figure(data=[go.Bar(x=categories, y=values, marker_color=f'{color_scheme[f"{current_theme}_text_opposite"]}')])
        
        # Update layout for better visualization
        fig.update_layout(
            title='Monthly Incident Distribution',
            xaxis_title='Months',
            yaxis_title='Cyber Incidents',
            margin=dict(l=50, r=50, t=50, b=50),
            font=dict(color=text_color),
            yaxis=dict(showgrid=True),
            xaxis=dict(showgrid=False)
        )

        # Create a card view using Streamlit's layout options
        with st.container(border=True):
            st.plotly_chart(fig, use_container_width=True)
            

    with col3:
        with st.container(border=True):
            st.markdown("**Top 5 Targeted Industries**")
            
            top_targeted_industries = [
                {
                    "industry": "Finance",
                    "symbol": "account_balance",
                },
                {
                    "industry": "Healthcare",
                    "symbol": "emergency",
                },
                {
                    "industry": "Government",
                    "symbol": "public",
                },
                {
                    "industry": "Education",
                    "symbol": "school",
                },
                {
                    "industry": "Critical Infrastructure",
                    "symbol": "dns",
                }
            ]
            
            for ele in top_targeted_industries:
                # Use a container with the custom class for hover effect
                st.markdown(
                    f'''
                    <div class="hover-effect" style="margin-bottom: 20px; ">
                        <div style="display: flex; justify-content: space-between" align-items: center;>
                            <div style="display: flex; align-items: center;">
                                <span class="material-symbols-outlined" style="margin-right: 8px;">{ele["symbol"]}</span>
                                <b>{ele["industry"]}</b>
                            </div>
                            <div style="display: flex; justify-content: space-between" align-items: center;>
                                <span class="material-symbols-outlined">keyboard_arrow_right</span>
                            </div>
                        </div>
                        
                    </div>
                    ''',
                    unsafe_allow_html=True
        )
            
    with col2:
        data = analysis_overview_data["attack_word_analysis"]

        data_df = pd.DataFrame(data)
        with st.container(border=True):
            st.markdown("**Trending Attack Words in India**")
            st.dataframe(data_df,
                    column_order=("trending_attack_words", "percentage", "impact_rate"),
                    hide_index=True,
                    width=None,
                    column_config={
                        "trending_attack_words": st.column_config.TextColumn(
                            "Trending Attack Words",
                        ),
                        "percentage": st.column_config.ProgressColumn(
                            "Attack Percentage",
                            format="%f%%",
                            min_value=0,
                            max_value=100,
                        ),
                        "impact_rate": st.column_config.SelectboxColumn(
                            "Impact Rate",
                            options=["Low", "Medium", "High", "Critical"],
                        ),
                    }, use_container_width=True)
        

    col1, col2 = st.columns([2, 2])

    with col1:
        with st.container(border=True):
            # Generate sample data: Date range and random incident counts
            np.random.seed(42)
            date_range = pd.date_range(start="2024-01-01", end="2024-03-31", freq='D')
            incident_counts = np.random.randint(1, 20, size=len(date_range))

            # Create a sample DataFrame
            data = pd.DataFrame({
                'Date': date_range,
                'Incidents': incident_counts
            })

            # Resample data to get weekly incident counts
            weekly_data = data.resample('W', on='Date').sum()

            # Calculate percentage change from the previous week
            weekly_data['Percent_Change'] = weekly_data['Incidents'].pct_change() * 100

            # Calculate mean and standard deviation
            mean_incidents = weekly_data['Incidents'].mean()
            std_dev_incidents = weekly_data['Incidents'].std()

            # Streamlit App
            # Display summary statistics
            # st.write(f"Mean Incidents per Week: {mean_incidents:.2f}")
            # st.write(f"Standard Deviation of Weekly Incidents: {std_dev_incidents:.2f}")
            # Plot a time-series graph using Plotly
            
            px.defaults.color_discrete_sequence = [color_scheme[f'{current_theme}_text_opposite']]
            fig = px.line(weekly_data, x=weekly_data.index, y='Incidents', title='Incident Volume Analysis', 
                        labels={'Date':'Date', 'Incidents':'Number of Incidents'})
            st.plotly_chart(fig)

        with st.container(border=True):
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
        with st.container(border=True):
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
                
            # # Directly using the datetime strings, no need to convert
            #     render_news_card(
            #         "Ransomware Attack on Power Grid", 
            #         "Critical infrastructure targeted, disrupting power supply in several states.", 
            #         "2024-09-04T20:03:33.000Z", 
            #         "CyberNews", 
            #         "https://cybernews.wiki", 
            #         "Cybersecurity", 
            #         "High", 
            #         "Global", 
            #         ["Cybersecurity", "Incident"]
            #     )

            #     render_news_card(
            #         "Surge in Phishing Attacks", 
            #         "Cybercriminals targeting government and financial institutions.", 
            #         "2024-09-04T20:03:33.000Z", 
            #         "CyberNews", 
            #         "https://cybernews.wiki", 
            #         "Cybersecurity", 
            #         "Medium", 
            #         "Global", 
            #         ["Cybersecurity", "Incident"]
            #     )

            #     render_news_card(
            #         "Malware Outbreak in IT Sector", 
            #         "Widespread infection affecting software development firms.", 
            #         "2024-09-04T20:03:33.000Z", 
            #         "CyberNews", 
            #         "https://cybernews.wiki", 
            #         "Cybersecurity", 
            #         "Low", 
            #         "Global", 
            #         ["Cybersecurity", "Incident"]
            #     )

            #     render_news_card(
            #         "Suspected State-Sponsored Cyber Attack", 
            #         "Critical government systems targeted, sensitive data compromised.", 
            #         "2024-09-04T20:03:33.000Z", 
            #         "CyberNews", 
            #         "https://cybernews.wiki", 
            #         "Cybersecurity", 
            #         "High", 
            #         "Global", 
            #         ["Cybersecurity", "Incident"]
            #     )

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

    # while True:
    #     # Update data
    #     st.session_state.data = update_data(st.session_state.data)
        
    #     # Recreate the chart with updated data
    #     fig = create_line_chart(st.session_state.data)
        
    #     # Update the displayed chart
    #     chart_placeholder.plotly_chart(fig, use_container_width=True, theme="streamlit")
        
    #     # Wait for UPDATE_INTERVAL seconds
    #     time.sleep(UPDATE_INTERVAL)