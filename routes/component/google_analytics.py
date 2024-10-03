import streamlit as st
import streamlit.components.v1 as components

def run_google_analytics():
    with open("./routes/component/google_analytics.html", "r") as f:
        html_code = f.read()
        components.html(html_code, height=0)