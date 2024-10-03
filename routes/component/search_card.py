import streamlit as st
import pandas as pd
import json
from datetime import datetime
import time
from streamlit_theme import st_theme

if "current_theme" not in st.session_state:
    st.session_state.current_theme = st_theme(key="123")["base"]
    
current_theme = st.session_state.current_theme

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
def render_search_card(id, title, text, summary, url , author, publish_date ):
    # Define the format string
    parsed_date = datetime.fromisoformat(publish_date.replace("Z", "+00:00"))

    # Format the timestamp
    formatted_timestamp = parsed_date.strftime('%d %B %Y, %I:%M %p %Z')


    return f"""
    <div style="border: 1px solid #d0d0d0; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); overflow: hidden; margin-bottom: 24px; background-color: {color_scheme[f'{current_theme}_card_bg']}; font-family: Arial, sans-serif;">
    <div style="border-bottom: 1px solid #e0e0e0; padding: 12px 16px; background-color: {color_scheme[f'{current_theme}_border']}; display: flex; justify-content: space-between; align-items: center;">
    </div>
    <div style="padding: 20px;">
        <h3 style="margin-top: 0; margin-bottom: 12px; font-size: 20px; line-height: 1.3; color: #1a1a1a;">
            <a href="{url}" target="_blank" style="font-size: 30px; font-variant: inherit; text-decoration: none; color: {color_scheme[f'{current_theme}_text_opposite']}; font-weight: bold;">
                {title if len(title) > 0 else text[0:100]}
            </a>
        </h3>
        <p style="margin: 0 0 30px 0; color: {color_scheme[f'{current_theme}_text_opposite']}; font-size: 15px; line-height: 1.6;">{summary if len(summary) <= 500 else summary[0:500] + "..."}</p>
        <div style="display: flex; justify-content: space-between; align-items: center; font-size: 13px; color: {color_scheme[f'{current_theme}_text_opposite']}; margin-bottom: 12px;">
            <span><strong>Posted at:</strong> {formatted_timestamp}</span>
            <a href="{url}" target="_blank" style="text-decoration: none; color: inherit;">
                <span><strong>Source:</strong> <u>{author}</u></span>
            </a>
        </div>
    </div>
    <div style="background-color: {color_scheme[f'{current_theme}_border']}; padding: 12px 16px; text-align: right;">
        <a href="{url}" target="_blank" style="text-decoration: none; color: {color_scheme[f'{current_theme}_hypertext']}; font-weight: bold; font-size: 14px;">
            Read Full Report →
        </a>
    </div>
</div>

    """

