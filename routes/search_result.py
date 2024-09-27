import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Exa-like Search UI", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS
custom_css = """
<style>
p {
    color: #f5f5f5;
}
body {
    font-family: Arial, sans-serif;
    max-width: 800px;
    margin: 0 auto;
    padding: 20px;
}
.search-container {
    margin-bottom: 20px;
}
.search-input {
    width: 100%;
    padding: 20px;
    font-size: 16px;
    border: 1px solid #ccc;
    border-radius: 4px;
    background-color: #000;
    color: #f5f5f5;
    transition: background-color 0.3s, color 0.3s;
}
.search-button {
    margin-top: 15px;
    padding: 10px 20px;
    background-color: #000;
    color: white;
    border: 1px solid #ccc; 
    border-radius: 4px;
    cursor: pointer;
    transition: background-color 0.3s, color 0.3s;
}
.search-button:hover {
    background-color: #fff;
    color: #000;
}
.popular-searches {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 20px;
}
.popular-search {
    background-color: #000;
    color: #f5f5f5;
    padding: 10px 10px;
    border-radius: 5px;
    border: 1px solid #ccc;
    font-size: 14px;
    cursor: pointer;
    transition: background-color 0.3s, color 0.3s;
}
.popular-search:hover {
    background-color: #fff;
    color: #000;
}
</style>
"""

# HTML content
html_content = f"""
{custom_css}
<h1 style="color: #F5F5F5">The Cyber Threats, <span style="color: #4285f4;">Organized</span></h1>
<p>We search using embeddings to understand meaning. <a href="#">Learn more</a></p>
<div class="search-container">
    <input type="text" class="search-input" placeholder="Try a search or paste a link to find similar">
    <button class="search-button">SEARCH</button>
</div>
<h4 style="color: #bfbfbf; margin-top: 40px;">POPULAR SEARCHES</h4>
<div class="popular-searches">
    <span class="popular-search">a short article about the early days of Google</span>
    <span class="popular-search">Start ups working on genetic sequencing</span>
    <span class="popular-search">Similar to https://waitbutwhy.com</span>
    <span class="popular-search">Samsung earnings report</span>
</div>
"""

# Streamlit app
components.html(html_content, height=600)


st.write("This is a Streamlit app with a custom search UI.")
