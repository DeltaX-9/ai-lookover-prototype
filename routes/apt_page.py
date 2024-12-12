import streamlit as st
from api.backend import get_apt_group

# Configure the page
st.set_page_config(
    page_title="APT Groups",
    page_icon="🔒",
    layout="wide"
)

# Custom CSS for better visualization
st.markdown("""
    <style>
    .apt-button {
        background-color: #262730;
        border: 1px solid #444;
        border-radius: 5px;
        padding: 10px;
        margin: 5px 0;
        cursor: pointer;
    }
    .apt-button:hover {
        border-color: #fff;
        background-color: #363740;
    }
    .apt-details {
        background-color: #1E1E1E;
        border: 1px solid #333;
        border-radius: 5px;
        padding: 15px;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Sample APT group list - replace with your actual list
apt_groups = get_apt_group()

# Title
st.title("🔒 APT Groups List")

# Search box
search = st.text_input("Search APT Groups", "")

#Sidebar for filtering
# st.sidebar.title("Filters")
# selected_industries = st.sidebar.multiselect(
#     "Filter by Target Industries",
#     sorted(set([industry 
#                for group in apt_groups.values()
#                for industry in group["target_industries"]]))
# )

# Main content area
for item in apt_groups:
    # Create expandable section for each APT
    with st.expander(f"📊 {item['actor_name']}"):
        st.markdown(f"""
            <div class='apt-details'>
            <h3>Description</h3>
            {item['actor_detail']}
            </div>
        """, unsafe_allow_html=True)

# Footer with information
st.markdown("---")
st.markdown("ℹ️ Click on any APT group to view detailed information")

# Add a download button for the complete list
if st.button("Download Complete APT List"):
    import json
    st.download_button(
        label="Download JSON",
        data=json.dumps(apt_groups, indent=2),
        file_name="apt_groups.json",
        mime="application/json"
    )