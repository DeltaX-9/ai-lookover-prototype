import streamlit as st
import json
import os
# E:/SIH-2024/ai-lookover-prototype/routes/data.json 
import streamlit_shadcn_ui as ui

# Add custom CSS for card styling and hover effects with fixed size
def add_custom_css():
    st.markdown("""
        <style>
        /* Default card style */
        .metric-card {
            background-color: #F5F5F5;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
            margin-bottom: 10px;
            # text-align: center;
                transition: transform 0.3s ease, box-shadow 0.3s ease;
            border: 2px solid transparent; /* Default border color */
            #height: 390px; /* Fixed card height */
            display: flex;
            flex-direction: column;
         justify-content: space-between;
        }
       .metric-card:hover {
            transform: scale(1.05);  /* Slightly enlarge the card */
            box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);  /* Make shadow more prominent */
        }
        /* High severity card - Red border */
        .high-severity-card {
            border: 2px solid red !important;
        }

        /* Title style */
        .metric-card-title {
            font-size: 18px;
            color: black; 
            margin-bottom: 10px;
        }

        /* Content style */
        .metric-card-content {
            font-size: 20px;
                font-weight: bold;
            margin-bottom: 10px;
            color: black; 
        }

        /* Description style */
        .metric-card-description {
            font-size: 14px;
            color: black; 
        }
        </style>
    """, unsafe_allow_html=True)

# Function to load data from JSON file
def load_data():
    if not os.path.isfile('E:/SIH-2024/ai-lookover-prototype/routes/data.json'):
        st.error("Data file not found!")
        return []
    with open('E:/SIH-2024/ai-lookover-prototype/routes/data.json', 'r') as file:
        return json.load(file)

# Function to display metric cards with data
def display_metric_cards(data):
    if not data:
        st.write("No data available.")
        return

    cols = st.columns(3)
    for i, entry in enumerate(data):
        if i % 3 == 0 and i > 0:
            cols = st.columns(3)

        col = cols[i % 3]
        with col:
            title = entry['content'].get('title', 'No Title')
            summary = entry['content'].get('summary', 'No Summary')
            threat_type = entry['threat_info'].get('threat_type', 'Unknown')
            sentiment = entry['analysis'].get('sentiment', 'Unknown')
            author = entry['metadata'].get('author', 'Unknown')
            tags = ' '.join(entry['metadata'].get('tags', []))
            severity = entry['threat_info'].get('severity', 'Unknown')  # Assuming severity is part of threat_info

            # Add high severity class if applicable
            card_class = 'metric-card high-severity-card' if severity == 'high' else 'metric-card'

            # Display the card using HTML and CSS
            st.markdown(f"""
                <div class="{card_class}">
                    <div class="metric-card-title">{title}</div>
                    <div class="metric-card-content">Summary: {summary}</div>
                    <div class="metric-card-description">
                        Threat Type: {threat_type}<br>
                        Sentiment: {sentiment}<br>
                        Author: {author}<br>
                        Tags: {tags}
                    </div>
                </div>
            """, unsafe_allow_html=True)

# Function to handle the home page and display cards
def home_page():
    st.title("Cyber Incident Dashboard")
    add_custom_css()  # Apply the custom CSS
    data = load_data()  # Load data from JSON file
    display_metric_cards(data)  # Display metric cards