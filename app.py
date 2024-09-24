from dotenv import load_dotenv
load_dotenv()
import streamlit as st
# from routes.pages1 import home_page
# from routes.scrapper_page import scrapper_page
from routes.search_page import search_page
from routes.intelligent_scrapper_page import intelligent_scrapper_page
from routes.screenshot_scrapper import screenshot_scrapper
#from streamlit_theme import st_theme

# Add meta tags and description



# Initialize session state for login
if "logged_in" not in st.session_state:
    st.session_state.logged_in = True


# Login and logout functions
def login():
    st.title("Log in")
    if st.button("Log in"):
        st.session_state.logged_in = True
        st.rerun()

def logout():
    st.title("Log out")
    if st.button("Log out"):
        st.session_state.logged_in = False
        st.experimental_user()


login_page = st.Page(login, title="Log in", icon=":material/login:")
logout_page = st.Page(logout, title="Log out", icon=":material/logout:")

# dashboard = st.Page(
#     "routes/pages1.py", title="Analysis Dashboard", icon=":material/dashboard:"
# )
bugs = st.Page("routes/cyber_news.py", title="Cyber Incident News Feed", icon=":material/newspaper:",url_path="news", default=True)

scrapper_page = st.Page("routes/scrapper_page.py", title="Cyber Incident Scrapper", icon=":material/travel_explore:")

search_page = st.Page("routes/search_page.py", title="Search Page", icon=":material/search:")

intelligent_scrapper_page = st.Page("routes/intelligent_scrapper_page.py", title="Intelligent Scrapper", icon=":material/extension:")

screenshot_scrapper = st.Page("routes/screenshot_scrapper.py", title="Screenshot Scrapper", icon=":material/screenshot:")

analysis_dashboard = st.Page("routes/analysis_dashboard.py", title="Analysis Dashboard", icon=":material/dashboard:", url_path="analysis")

cyber_map = st.Page("routes/cyber_map.py", title="Cyber Map", icon=":material/map:", url_path="map")

# current_theme = st_theme()["base"]

# st.session_state.current_theme = current_theme


if st.session_state.logged_in:
    pg = st.navigation(
        {
            "Dashboard": [bugs, analysis_dashboard, cyber_map],
            "Tools": [scrapper_page,search_page, intelligent_scrapper_page, screenshot_scrapper ],
            "Account": [logout_page],

        }
    )
else:
    pg = st.navigation([login_page])

pg.run()