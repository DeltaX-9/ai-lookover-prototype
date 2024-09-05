# import streamlit as st
# from pathlib import Path
# # Set layout to wide
# st.set_page_config(layout="wide")

# # Title and description
# st.title("Scrapper Sources")
# st.write("This page allows you to enable the scrapper to scrape data from the web. After enabling the scrapper, you can customize the scrapper to scrape data from a specific website.")

# # Create a row of 4 columns
# row1 = st.columns(4)

# sources = ["Twitter (X)", "Instagram",""]

# columns = st.columns(2)

# with columns[0]:
#     tile = columns[0].container(border=True)
#     tile.header("Sources")

#     source = tile.selectbox("Select Source", sources)
    
#     tile.divider()

#     tile.header("Schedule Scrapper") 




# with columns[1]:
#     tile = columns[1].container(border=True)
#     tile.header("Customize Scrapper")
#     expander = tile.expander("See explanation")
#     expander.tabs(["How to customize scrapper", "How to enable scrapper"])
import streamlit as st
from pathlib import Path

# Set layout to wide
st.set_page_config(layout="wide")

def scrapper_page():
    # Title and description
    st.title("Scrapper Sources")
    st.write("This page allows you to enable the scrapper to scrape data from the web. After enabling the scrapper, you can customize the scrapper to scrape data from a specific website.")

    # Create columns
    columns = st.columns(2)

    with columns[0]:
        st.header("Sources")
        sources = ["Twitter (X)", "Instagram", "Other"]
        source = st.selectbox("Select Source", sources)
        st.write(f"You selected: {source}")
    
    with columns[1]:
        st.header("Customize Scrapper")
        expander = st.expander("See explanation")
        expander.write("How to customize scrapper and how to enable it.")
