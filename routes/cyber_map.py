import folium
import pandas as pd
import streamlit as st
from streamlit_folium import folium_static
import os
import json
from folium.plugins import Fullscreen  # Import Fullscreen plugin

st.set_page_config(layout="wide")

# Add GeoJson layer with popup to show more info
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

st.title("Cyber Attack Cases in India")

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
        fields=['state_code'],
        aliases=['State Code: '],
    ),
    popup=folium.GeoJsonPopup(
        fields=['state_code'],  # Use state_code as the key to match with CSV
        aliases=['State Code: '],
        labels=False,
    )
).add_to(m)

folium.TileLayer('CartoDB positron', name='Light Mode').add_to(m)
folium.TileLayer('CartoDB dark_matter', name='Dark Mode').add_to(m)

# Add layer control
folium.LayerControl().add_to(m)

# Display the map with full width
folium_static(m, width=1200)

# Save map as HTML in memory
map_html = m._repr_html_().encode('utf-8')

# Create a download button in Streamlit
st.download_button(
    label="Download Map",
    data=map_html,
    file_name="cyberattack_map.html",
    mime="text/html"
)