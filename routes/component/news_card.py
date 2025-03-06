import streamlit as st
import pandas as pd
import json
from datetime import datetime
import time
from streamlit_theme import st_theme
import tldextract
from streamlit.components.v1 import html
from routes.helper.input_filter import alphanumeric_to_string
import re
import html

def clean_string(text):
    # Step 1: Remove escape sequences
    text = re.sub(r'[\n\t\r]', ' ', text)
    
    # Step 2: Unescape HTML entities
    text = html.unescape(text)
    
    # Step 3: Remove extra spacing (leading, trailing, and multiple spaces)
    text = ' '.join(text.split())
    
    return text

def convert_timestamp_to_elastic_index(timestamp_str):
    # Parse the timestamp string into a datetime object
    dt = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
    
    # Simply use the current month and year from the timestamp
    year = dt.year
    month = dt.month
    
    # Format the string
    return f"scraped-threats-data-{year}-{month:02d}"

    
current_theme = "dark"


# # Define your javascript
# my_js = """
# alert("Hola mundo");
# """

# # Wrapt the javascript as html code
# my_html = f"<script>{my_js}</script>"

# # Execute your app
# st.title("Javascript example")
# html(my_html)

# ## print(current_theme)

color_scheme = {
    "dark_card_bg": "#141414",
    "dark_text": "#000",
    "dark_text_opposite": "#F5F5F5",
    "dark_border": "#212121",
    "dark_bg_selected": "#F5F5F5",
    "dark_hypertext": "#2e9aff",
    "light_card_bg": "#fff",
    "light_text": "#fff",
    "light_text_opposite": "#000",
    "light_border": "#f0f0f0",
    "light_bg_selected": "#d4d4d4",
    "light_hypertext": "#2e9aff"
}
def render_news_card(title, summary, date_string, source, link, threat_info=[], region="Global", tags=["Cybersecurity"], item_id=None):
    # Define the format string
    # print("Data String:", date_string)
    date_string = date_string.replace('Z', '+00:00')
    # Parse the date-time string
    parsed_date = datetime.fromisoformat(date_string)
    # Format the timestamp
    formatted_timestamp = parsed_date.strftime('%d %B %Y')
    
    if tags is None or len(tags) == 0:
        tags = ["Cybersecurity", "Incident"]
    
    tag_html = "".join([f'<span style="background-color: #e0e0e0; color: #333; padding: 2px 6px; border-radius: 4px; font-size: 11px; margin-right: 5px;">{tag}</span>' for tag in tags])
    
    severity_levels = {"critical": 4, "high": 3, "medium": 2, "low": 1, "Critical": 4, "High": 3, "Medium": 2, "Low": 1}
    if threat_info:
        highest_severity = max(threat_info, key=lambda x: severity_levels[x["severity"]])["severity"]
        threat_types = " , ".join(set([" ".join([word.capitalize() if not word[0].isupper() else word for word in item["threat_type"].split()]) for item in threat_info if "threat_type" in item]))
    else:
        highest_severity = "low"
        threat_types = "Unknown"
    
    priority_colors = {
        "Low": "#28a745",
        "Medium": "#ffc107",
        "High": "#dc3545",
        "Critical": "#dc3545",
        "low": "#28a745",
        "medium": "#ffc107",
        "high": "#dc3545",
        "critical": "#dc3545"
    }

    # Create the CSS without f-string
    summary_css = """
        .summary-container {
            position: relative;
            max-height: 100px;
            overflow: hidden;
            transition: max-height 0.3s ease-out;
        }
        
        .summary-container.expanded {
            max-height: none;
        }
        
        .fade-bottom {
            position: absolute;
            bottom: 0;
            left: 0;
            width: 100%;
            height: 30px;
            background: linear-gradient(transparent, """ + color_scheme[f"{current_theme}_card_bg"] + """);
            pointer-events: none;
        }
        
        .read-more-btn {
            color: """ + color_scheme[f"{current_theme}_hypertext"] + """;
            cursor: pointer;
            font-size: 14px;
            font-weight: bold;
            margin-top: 8px;
            display: inline-block;
        }
        
        .read-more-btn:hover {
            text-decoration: underline;
        }

        a:hover {
            text-decoration: underline;
        }

        .alpha:hover {
            text-decoration: underline;
        }
    """
    index_name = convert_timestamp_to_elastic_index(date_string)
    # print(index_name)
    summary = summary.replace("\n", "<br>")
    title = title.replace("\n", "<br>")
    ## Slice the threat_types to 100 characters
    if len(threat_types) > 100:
        threat_types = threat_types[:100] + "..."
    
    return f"""
    <style>{summary_css}</style>
    <div style="border: 1px solid #d0d0d0; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); overflow: hidden; margin-bottom: 24px; background-color: {color_scheme[f"{current_theme}_card_bg"]}; font-family: Arial, sans-serif;">
        <div style="border-bottom: 1px solid #e0e0e0; padding: 12px 16px; background-color: {color_scheme[f"{current_theme}_border"]}; display: flex; justify-content: space-between; align-items: center;">
            <span style="font-weight: bold; color:{color_scheme[f"{current_theme}_text_opposite"]}; font-size: 13px;">Classification: {threat_types}</span>
            <span style="display: inline-block; padding: 3px 8px; border-radius: 12px; font-weight: bold; font-size: 10px; background-color: {priority_colors[highest_severity]}; color: white;">
                {highest_severity.capitalize()}
            </span>
        </div>
        <div style="padding: 20px;">
            <h3 style="margin-top: 0; margin-bottom: 12px; font-size: 20px; line-height: 1.3; color: #1a1a1a;">
                <a href="{link}" target="_blank" style="font-size: 30px; font-variant: inherit; text-decoration: none; color: {color_scheme[f"{current_theme}_text_opposite"]}; font-weight: bold">{title if len(title) > 0 else "Unknown Attack"}</a>
            </h3>
            <div class="summary-container">
                <p style="margin: 0 0 16px 0; color: {color_scheme[f"{current_theme}_text_opposite"]}; font-size: 15px; line-height: 1.6;">{summary}</p>
                <div class="fade-bottom"></div>
            </div>
            <div style="margin-top: 30px; display: flex; justify-content: space-between; align-items: center; font-size: 13px; color: {color_scheme[f"{current_theme}_text_opposite"]}; margin-bottom: 12px;">
                <span>Posted at: <strong>{formatted_timestamp}</strong> </span>
                <a href="{link}" target="_blank" style="text-decoration: none; color: inherit;"><span>Source: <strong>{clean_string(source)}</strong> [<u>{(tldextract.extract(link)).domain.capitalize()}</u>]</span></a>
                <span>Region: <strong>{region}</strong></span>
            </div>
            <div style="margin-top: 12px;">
                {tag_html}
            </div>
        </div>
        <div style="background-color: {color_scheme[f"{current_theme}_border"]};display: flex;justify-content: space-between;align-items: center;padding: 12px 16px;">
            <a class="alpha"  onclick="return helloworld();" href="{'/news-details?id='+item_id}"target="_self"style="text-decoration: none;color: {color_scheme[f"{current_theme}_hypertext"]};font-weight: bold;font-size: 14px;margin-left: 0;">Read Full Report</a>
            <a class="alpha" href="{'?ai=true&id='+item_id+'&index='+index_name}"target="_self"style="text-decoration: none;color: {color_scheme[f"{current_theme}_hypertext"]};font-weight: bold;font-size: 14px;margin-right: 0;">Chat with AI →</a>
        </div>
    </div>
    """
