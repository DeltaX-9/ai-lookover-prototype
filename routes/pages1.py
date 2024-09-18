# import streamlit as st
# import json
# import os
# from datetime import datetime

# # Constants
# DATA_FILE_PATH = 'buffer1.json'
# SEVERITY_COLORS = {
#     'high': '#FFCCCB',  # Light red for high severity
#     'medium': '#FFFACD',  # Light yellow for medium severity
#     'low': '#D9F0FF',  # Light cyan for low severity
# }

# def load_custom_css():
#     st.markdown("""
#     <style>
#     .metric-card {
#         background-color: #FFFFFF;
#         border-radius: 10px;
#         padding: 20px;
#         box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
#         margin-bottom: 20px;
#         transition: transform 0.3s ease, box-shadow 0.3s ease;
#         border: 2px solid #E0E0E0;
#         display: flex;
#         flex-direction: column;
#         justify-content: space-between;
#         cursor: pointer;
#     }
#     .metric-card:hover {
#         transform: translateY(-5px);
#         box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
#     }
#     .card-title {
#         font-size: 18px;
#         font-weight: bold;
#         color: #333333;
#         margin-bottom: 10px;
#     }
#     .card-content {
#         font-size: 16px;
#         color: #555555;
#         margin-bottom: 15px;
#     }
#     .card-metadata {
#         font-size: 14px;
#         color: #777777;
#     }
#     .tag {
#         display: inline-block;
#         background-color: #E0E0E0;
#         padding: 2px 8px;
#         border-radius: 12px;
#         margin-right: 5px;
#         font-size: 12px;
#     }
#     .severity-indicator {
#         font-weight: bold;
#         text-transform: uppercase;
#     }
#     </style>
#     """, unsafe_allow_html=True)

# def load_data(file_path):
#     if not os.path.isfile(file_path):
#         st.error(f"Data file not found: {file_path}")
#         return []
#     try:
#         with open(file_path, 'r') as file:
#             return json.load(file)
#     except json.JSONDecodeError:
#         st.error("Error decoding JSON data. Please check the file format.")
#         return []

# def format_date(date_string):
#     date_object = datetime.strptime(date_string, "%a %b %d %H:%M:%S %z %Y")
#     return date_object.strftime("%Y-%m-%d %H:%M:%S")

# def display_metric_card(entry):
#     title = entry['content'].get('title', 'No Title')
#     summary = entry['content'].get('summary', 'No Summary')
#     created_at = format_date(entry['created_at'])
#     author = entry['metadata'].get('author', 'Unknown')
#     source_name = entry['source'].get('name', 'Unknown')
#     source_url = entry['source'].get('url', '#')
#     threat_type = entry['threat_info'].get('threat_type', 'Unknown')
#     category = entry['threat_info'].get('category', 'Unknown')
#     severity = entry['threat_info'].get('severity', 'low').lower()
#     keywords = ', '.join(entry['content'].get('keywords', []))

#     card_color = SEVERITY_COLORS.get(severity, '#FFFFFF')

#     # Determine the redirection URL based on the severity
#     if severity == 'high':
#         redirect_url = f"http://localhost:8501/chat?q={title}"
#         target = "_self"
#     else:
#         redirect_url = source_url
#         target = "_blank"

#     # Use <a> tag to make the entire card clickable and open the correct page
#     card_html = f"""
#     <a href="{redirect_url}" target="{target}" style="text-decoration: none; color: inherit;">
#         <div class="metric-card" style="background-color: {card_color};">
#             <div class="card-title">{title}</div>
#             <div class="card-content">{summary}</div>
#             <div class="card-metadata">
#                 <strong>Created:</strong> {created_at}<br>
#                 <strong>Author:</strong> {author}<br>
#                 <strong>Source:</strong> {source_name}<br>
#                 <strong>Threat Type:</strong> {threat_type}<br>
#                 <strong>Category:</strong> {category}<br>
#                 <strong>Severity:</strong> <span class="severity-indicator">{severity}</span><br>
#                 <strong>Keywords:</strong> {keywords}
#             </div>
#         </div>
#     </a>
#     """
#     st.markdown(card_html, unsafe_allow_html=True)

# def display_metric_cards(data):
#     if not data:
#         st.info("No data available.")
#         return

#     cols = st.columns(2)
#     for i, entry in enumerate(data):
#         with cols[i % 2]:
#             display_metric_card(entry)

# def home_page():
#     load_custom_css()

#     st.title("Cyber Incident Dashboard")
    
#     data = load_data(DATA_FILE_PATH)
#     display_metric_cards(data)

#     # Add JavaScript for opening links in new tab
#     st.markdown("""
#     <script>
#     const cards = document.getElementsByClassName('metric-card');
#     for (let card of cards) {
#         card.addEventListener('click', function() {
#             window.open(this.getAttribute('data-url'), '_blank');
#         });
#     }
#     </script>
#     """, unsafe_allow_html=True)


# home_page()