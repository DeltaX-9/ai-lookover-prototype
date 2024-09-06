from dotenv import load_dotenv
load_dotenv()
import streamlit as st
from routes.pages1 import home_page
# from routes.scrapper_page import scrapper_page
from routes.search_page import search_page
from routes.intelligent_scrapper_page import intelligent_scrapper_page
from routes.screenshot_scrapper import screenshot_scrapper

# Initialize session state for login
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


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
<<<<<<< HEAD
        st.experimental_user()


login_page = st.Page(login, title="Log in", icon=":material/login:")
logout_page = st.Page(logout, title="Log out", icon=":material/logout:")

# # Page navigation
# if st.session_state.logged_in:
#     # Create a sidebar for page navigation
#     page = st.sidebar.selectbox(
#         "Navigate",
#         ["Dashboard", "Bug Reports", "Scrapper", "Log out", "Search Page", "Intelligent Scrapper","Screenshot Scrapper"]
#     )

#     # Show different pages based on selection
#     if page == "Dashboard":
#         home_page()  # Function defined in pages1.py
#     elif page == "Bug Reports":
#         st.title("Bug Reports")
#         st.write("This is the bug reports page.")  # You can extend this as per your requirements
#     elif page == "Scrapper":
#         scrapper_page()  # Function defined in scrapper_page.py
#     elif page == "Log out":
#         logout()

#     elif page == "Search Page":
#         search_page()

#     elif page == "Intelligent Scrapper":
#         intelligent_scrapper_page()

#     elif page == "Screenshot Scrapper":
#         screenshot_scrapper()

# else:
#     # If not logged in, show the login page
#     login()

dashboard = st.Page(
    "routes/pages1.py", title="Dashboard", icon=":material/dashboard:", default=True
)
bugs = st.Page("routes/pages2.py", title="Bug reports", icon=":material/bug_report:")

scrapper_page = st.Page("routes/scrapper_page.py", title="Scrapper", icon=":material/travel_explore:")
=======
        st.rerun()
>>>>>>> 6db3fec26cf3a577250a832e2e616df3e7e00f3d

if st.session_state.logged_in:
    pg = st.navigation(
        {
            "Reports": [dashboard, bugs ],
            "Account": [logout_page],
            "Tools": [scrapper_page]
            # "Tools": [search, history],
        }
    )
else:
    pg = st.navigation([login_page])

pg.run()