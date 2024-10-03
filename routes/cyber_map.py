import folium
import pandas as pd
import streamlit as st
from streamlit_folium import folium_static
import os
import json
from folium.plugins import Fullscreen  # Import Fullscreen plugin

st.set_page_config(layout="wide", page_title="Cyber Attack Map", page_icon="🌐",initial_sidebar_state="expanded")
from routes.component.google_analytics import run_google_analytics

## run_google_analytics()# Add GeoJson layer with popup to show more info
def style_function(feature):
    state_code = feature['properties']['state_code']
    # Find matching row in the dataset
    row = dataset[dataset['state_code'] == state_code]
    if not row.empty:
        attack_info = f"""
        State: {row.iloc[0]['st_nm']}<br>
        Number of Attacks: {row.iloc[0]['Number of Attacks']}<br>
        Type of Attack: {row.iloc[0]['Type of Attack']}<br>
        Severity: {row.iloc[0]['Severity']}<br>
        Active Threats: {row.iloc[0]['Active Threats']}<br>
        """
    else:
        attack_info = "No Data"
    return attack_info

st.title("🇮🇳 India: Cyber Attack Map")

st.write(
    """
    This map shows the number of cyber attack cases in each state of India.

    Hover over each state to see more information about the number of attacks, type of attack, severity, and active threats.    
    """
    
)

st.info("You can view now the Map in Fullscreen", icon="🌐")
# Load the dataset (CSV)
dataset = pd.read_csv('./data/cyberattack_cases_india.csv')

# Load the geojson file
with open('./data/states_india.geojson') as f:
    geojson = json.load(f)



with open("./data/cyberattack_cases_india.json", "r") as file:
    cyber_attack_cases_data = json.load(file)

for feature in geojson["features"]:
    state_name = feature["properties"]["st_nm"]
    
    # Check if the state exists in the cyberattack cases data
    if state_name in cyber_attack_cases_data:
        # Merge the cyberattack data into the properties of the corresponding state
        feature["properties"].update(cyber_attack_cases_data[state_name])


# Ensure 'state_code' in the dataset is of type string
dataset['state_code'] = dataset['state_code'].astype(str)




# Initialize the map centered on India
m = folium.Map(location=[23.47, 77.94], tiles='CartoDB positron', name="Light Map", zoom_start=5, attr='My Data Attribution')
Fullscreen().add_to(m)

# Create Choropleth layer using the 'Number of Attacks'
folium.Choropleth(
    geo_data=geojson,
    name="choropleth",
    data=dataset,
    columns=["state_code", "Number of Attacks"],
    key_on="feature.properties.state_code",  # Ensures state_code is used for matching
    fill_color="YlOrRd",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Number of Attacks",
).add_to(m)

folium.GeoJson(
    geojson,
    name="State Info",
    style_function=lambda x: {'fillColor': '#ffffff', 'color': 'black', 'weight': 0.5, 'dashArray': '5, 5'},
    tooltip=folium.GeoJsonTooltip(
        fields=['st_nm', 'Number of Attacks'],
        aliases=['Name:', 'Attacks:'],
        labels=True,
    ),
    popup=folium.GeoJsonPopup(
        fields=['st_nm', 'Number of Attacks', 'Type of Attack', 'Severity', 'Active Threats'],
        aliases=['Name:', 'Attacks:', 'Type:', 'Severity:', 'Active Threats:'],
        labels=True,
    )
).add_to(m)


folium.TileLayer('CartoDB positron', name='Light Mode').add_to(m)
folium.TileLayer('CartoDB dark_matter', name='Dark Mode').add_to(m)

# Add layer control
folium.LayerControl().add_to(m)

# Display the map with full width
folium_static(m, width=1200, height=800)

# Save map as HTML in memory
map_html = m._repr_html_().encode('utf-8')

# Create a download button in Streamlit
st.download_button(
    label="Download Map",
    data=map_html,
    file_name="cyberattack_map.html",
    mime="text/html"
)

# import streamlit as st
# import pandas as pd
# import time
# from datetime import datetime, timedelta
# import random

# # Sample data generation function
# def generate_sample_data():
#     attack_types = ["SMTP Protection Violation", "Web Server Enforcement Violation", "SQL Injection Attempt", "DDoS Attack"]
#     countries = ["United States", "China", "Russia", "Brazil", "India", "Germany", "UK", "France"]
    
#     attack = random.choice(attack_types)
#     source = random.choice(countries)
#     destination = random.choice(countries)
#     timestamp = datetime.now() - timedelta(seconds=random.randint(0, 300))
    
#     return {
#         "timestamp": timestamp.strftime("%H:%M:%S"),
#         "attack_type": attack,
#         "source": source,
#         "destination": destination
#     }

# # Initialize session state
# if 'data' not in st.session_state:
#     st.session_state.data = []

# # Streamlit app
# st.title("Cyber Threat Activity Feed")

# # Display current attack rate
# current_rate = st.empty()

# # Container for the feed
# feed_container = st.container()

# # Update loop
# while True:
#     # Generate new data
#     new_data = generate_sample_data()
#     st.session_state.data.append(new_data)
    
#     # Keep only the last 10 entries
#     st.session_state.data = st.session_state.data[-10:]
    
#     # Update the feed
#     with feed_container:
#         for item in reversed(st.session_state.data):
#             st.markdown(f"""
#             🔴 **{item['attack_type']}**  
#             {item['timestamp']} {item['source']} → {item['destination']}
#             """)
    
#     # Update current rate
#     current_rate.text(f"Current rate: {len(st.session_state.data)} attacks/minute")
    
#     # Wait for a short interval
#     time.sleep(3)
    
#     # Rerun the app
#     st.rerun()