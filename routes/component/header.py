import streamlit as st

def render_header(current_page):
    current_theme = "dark"
    color_scheme = {
        "dark_card_bg": "#000",
        "dark_text": "#000",
        "dark_text_opposite": "#F5F5F5",
        "dark_border": "#2b2b2b",
        "dark_bg_selected": "#F5F5F5",
        "light_card_bg": "#fff",
        "light_text": "#fff",
        "light_border": "#f0f0f0",
        "light_bg_selected": "#d4d4d4"
    }
    
    # Custom CSS
    st.markdown(f"""
    <style>
    @media (min-width: 769px) {{
        #MainMenu {{visibility: hidden;}}
        header {{visibility: hidden;}}
        footer {{visibility: hidden;}}
        .stDeployButton {{display: none;}}
        a.header-link {{
            color: {color_scheme[f'{current_theme}_text_opposite']};
            text-decoration: none;
            margin: 0 5px;
            padding: 5px 10px;
            border-radius: 5px;
            transition: background-color 0.3s ease, color 0.3s ease;
            background-color: transparent;
            border-right: 1px solid {color_scheme[f'{current_theme}_border']};
            border-left: 1px solid {color_scheme[f'{current_theme}_border']};
        }}
        a.header-link:hover {{
            color: {color_scheme[f'{current_theme}_text']};
            background-color: {color_scheme[f'{current_theme}_bg_selected']};
        }}
        .custom-header {{
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            z-index: 999;
            background-color: {color_scheme[f'{current_theme}_card_bg']};
            padding: 10px;
            border-bottom: 1px solid {color_scheme[f'{current_theme}_border']};
        }}

        .block-container {{
            padding-top: 0rem;
            padding-bottom: 0rem;
            padding-left: 0rem;
            padding-right: 0rem;
        }}
        /* Removes padding between nav and main content */
        .main > div {{
            padding-top: 0rem;
        }}
        /* Removes padding above header */
        .appview-container .main .block-container {{
            padding-top: 2rem;    
            padding-right: 5rem;
            padding-left: 5rem;
            padding-bottom: 5rem;
        }}
    }}
    @media (max-width: 768px) {{
        .custom-header {{
            display: none;
        }}
        #MainMenu {{visibility: hidden;}}
        header {{visibility: hidden;}}
        footer {{visibility: visible;}}
        .stDeployButton {{display: inline-block;}}
        .block-container {{
            padding-top: 0rem;
            padding-bottom: 0rem;
            padding-left: 0rem;
            padding-right: 0rem;
        }}
        /* Removes padding between nav and main content */
        .main > div {{
            padding-top: 0rem;
        }}
        /* Removes padding above header */
        .appview-container .main .block-container {{
            padding-top: 0rem;    
            padding-right: 0.8rem;
            padding-left: 0.8rem;
            padding-bottom: 0rem;
        }}
    }}
    </style>
    """, unsafe_allow_html=True)

    header_pages = [
        {"name": "News Feed", "link": "/", "icon": "📰", "target": "_self"},
        {"name": "Analysis Dashboard", "link": "/analysis", "icon": "📊", "target": "_self"},
        {"name": "Search Engine (Real-Time)", "link": "/search", "icon": "🔍", "target": "_self"},
        {"name": "Real-Time Cyber Threat Attack", "link": "https://map.cybernews.wiki/", "icon": "🗺️", "target": "_blank"},
        {"name": "Scrappers", "link": "/scrapper", "icon": "🤖", "target": "_self"},
        {"name": "Report Generation", "link": "/scrapper", "icon": "📄", "target": "_self"},
        {"name": "SIH 2024 | About Us", "link": "/about", "icon": "ℹ️", "target": "_self"},
        # {"name": "Threats Details", "link": "/news-details", "icon": "ℹ️", "target": "_self"},

    ]

    for page in header_pages:
        if page["name"] == current_page:
            header_pages.remove(page)
            break

    # Define the header HTML
    header_html = f"""
    <div class="custom-header">
        <nav class="header-nav" style="display:flex;justify-content:center;">
            {"".join([f'<a href="{page["link"]}" class="header-link" target="{page["target"]}">{page["icon"]} - {page["name"]}</a>' for page in header_pages])}
        </nav>
    </div>
    """

    # Display the header
    st.markdown(header_html, unsafe_allow_html=True)

# def main():
#     # Create a placeholder for the header
#     header_placeholder = st.empty()
    
#     # Sidebar content
#     with st.sidebar:
#         st.header("Sidebar")
#         st.write("This is a sidebar content.")
    
#     # Check if the sidebar is expanded
#     is_sidebar_expanded = st.session_state.get('sidebar_expanded', False)
    
#     # Render the header based on sidebar state
#     if is_sidebar_expanded:
#         header_placeholder.markdown(
#             """
#             <style>
#             .custom-header { left: 21rem; width: calc(100% - 21rem); }
#             .main-content { margin-left: 21rem; }
#             </style>
#             """,
#             unsafe_allow_html=True
#         )
#     else:
#         header_placeholder.empty()
    
#     # Render the main header
#     render_header("Your Current Page Name")
    
#     # Your main app content goes here
#     st.title("Your App Title")