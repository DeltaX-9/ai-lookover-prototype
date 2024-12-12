from dotenv import load_dotenv
load_dotenv()
import streamlit as st
from routes.component.google_analytics import run_google_analytics
run_google_analytics()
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

scrapper_page = st.Page("routes/scrapper_page.py", title="Cyber Incident Scrapper", icon=":material/travel_explore:", url_path="scrapper")

search_page = st.Page("routes/search_page.py", title="Search Engine", icon=":material/search:", url_path="search")

intelligent_scrapper_page = st.Page("routes/intelligent_scrapper_page.py", title="Intelligent Scrapper", icon=":material/extension:")

screenshot_scrapper = st.Page("routes/screenshot_scrapper.py", title="Screenshot Scrapper", icon=":material/screenshot:")

analysis_dashboard = st.Page("routes/analysis_dashboard.py", title="Analysis Dashboard", icon=":material/dashboard:", url_path="analysis")

cyber_map = st.Page("routes/cyber_map.py", title="India Cyber Map", icon=":material/map:", url_path="map")

search_result = st.Page("routes/search_result.py", title="Search Result", icon=":material/search:", url_path="search_result")

report_generation = st.Page("routes/report_generation.py", title="Report Generation", icon=":material/assignment:", url_path="report")

about_page = st.Page("routes/about_page.py", title="About", icon=":material/info:", url_path="about")

news_details_page = st.Page("routes/news_details.py", title="News Details Page", icon=":material/info:", url_path="news-details")

ioc_page  = st.Page("routes/ioc_page.py", title="IOC Analyzer", icon=":material/insights:", url_path="ioc")

apt_page  = st.Page("routes/apt_page.py", title="APT Analyze", icon=":material/insights:", url_path="apt")

apt_page_detail = st.Page("routes/apt_page_details.py", title="APT Details", icon=":material/insights:", url_path="apt-details")


research_page = st.Page("routes/research_page.py", title="Research Page", icon=":material/insights:", url_path="research")

serach_advance_page = st.Page("routes/search_advance.py", title="Search Advance", icon=":material/search:", url_path="search-advance")

# current_theme = st_theme()["base"]

# st.session_state.current_theme = current_theme



if st.session_state.logged_in:
    pg = st.navigation(
        {
            "Dashboard": [bugs, analysis_dashboard, search_page ,cyber_map, serach_advance_page],
            "Tools": [scrapper_page,intelligent_scrapper_page, screenshot_scrapper, report_generation, about_page ],
            "Account": [logout_page],
            "Other Page": [news_details_page, ioc_page, apt_page , apt_page_detail]
        }
    )

    try:
        if "ai" in st.query_params:
            st.session_state.id_for_ai = st.query_params["id"]
            st.session_state.index_for_ai = st.query_params["index"]
            bugs = st.Page("routes/cyber_news.py", title="Cyber Incident News Feed", icon=":material/newspaper:",url_path="news")
            ai_chat = st.Page("routes/ai_chat.py", title="AI Chat", icon=":material/chat:", url_path="chat", default=True)
            pg = st.navigation(
        {
            "Dashboard": [bugs, analysis_dashboard, search_page ,cyber_map],
            "Tools": [scrapper_page,intelligent_scrapper_page, screenshot_scrapper, search_result ],
            "Account": [logout_page],
            "AI": [ai_chat]
        }
    )   
    
    except:
        pass

    
else:
    pg = st.navigation([login_page])

pg.run()