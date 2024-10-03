import streamlit as st
from services.rss_feed_request import get_hacker_news_feed
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
import random
from streamlit_theme import st_theme
from api.backend import get_rss_feed, get_twitter_data
import time
st.set_page_config(page_title="Cyber News Feed Scraper", layout="wide")


current_theme_base = st_theme()

if current_theme_base:
    current_theme = current_theme_base["base"]
else:
    current_theme = "light"

bg_color = ""
if current_theme == "light":
    bg_color = "#f0f2f6"    
    text_color = "#000000"
    tab_selected_bg_color = "#d4d4d4"
else:
    bg_color = "#1e2130"
    text_color = "#ffffff"
    tab_selected_bg_color = "#2d324d"

# Configure page

# Styling
st.markdown(f"""
<style>
    .reportview-container {{
        background: #0e1117;
    }}
    .main {{
        color: #ffffff;
    }}
    .stButton>button {{
        color: #ffffff;
        background-color: #262730;
        border: 1px solid #ffffff;
    }}
    .stSelectbox {{
        color: #000;
    }}
    .stTextInput>div>div>input {{
        color: #fff;
    }}
    .stTabs [data-baseweb="tab-list"] {{
        gap: 2px;
    }}
    .stTabs [data-baseweb="tab"] {{
        background-color: {bg_color};
        border-radius: 4px 4px 0px 0px;
        padding: 10px 20px;
        color: {text_color};
    }}
    .stTabs [aria-selected="true"] {{
        background-color: {tab_selected_bg_color};
    }}

    div[data-baseweb="select"] > div {{
        color: black; /* default color */
    }}

    /* Change color of selected items */
    div[data-baseweb="select"] span {{
        color: black; /* color of selected items */
    }}
</style>
""", unsafe_allow_html=True)

# Sample data generation functions
def generate_sample_twitter_data(query, count=100):
    data = []
    for i in range(count):
        data.append({
            'text': f"Sample tweet about {query} #{i+1}",
            'created_at': datetime.now() - timedelta(hours=random.randint(1, 72)),
            'author_id': f"user_{random.randint(1000, 9999)}",
        })
    return pd.DataFrame(data)

def generate_sample_reddit_data(subreddit, limit=100):
    data = []
    for i in range(limit):
        data.append({
            'title': f"Sample Reddit post about {subreddit} #{i+1}",
            'score': random.randint(1, 1000),
            'created_utc': datetime.now() - timedelta(hours=random.randint(1, 168)),
            'author': f"redditor_{random.randint(1000, 9999)}",
            'num_comments': random.randint(0, 500),
        })
    return pd.DataFrame(data)

def generate_sample_rss_data(url):
    data = []
    for i in range(20):  # Generating 20 sample RSS entries
        data.append({
            'title': f"Sample RSS entry #{i+1} from {url}",
            'link': f"https://example.com/entry/{i+1}",
            'published': datetime.now() - timedelta(hours=random.randint(1, 168)),
            'summary': f"This is a summary of the RSS entry #{i+1}. It contains sample content.",
        })
    return pd.DataFrame(data)

# Main app
st.title("Cyber News Feed Scraper")

st.info("This is a Simulation of a Data Scraping from Web for Intelligence Agencies. We keep Scraping Data from Twitter, Reddit, News Websites and RSS Feeds in Real Time on Backend, to provide you with the latest information.", icon="ℹ️")

# Initialize session state
if 'twitter_data' not in st.session_state:
    st.session_state.twitter_data = pd.DataFrame()
if 'reddit_data' not in st.session_state:
    st.session_state.reddit_data = pd.DataFrame()
if 'rss_data' not in st.session_state:
    st.session_state.rss_data = pd.DataFrame()

# Tabs for different scrapers
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Twitter Scraper", "Reddit Scraper", "Website Scraper & Crawler", "RSS Feed Scraper", "Screen-Shot Scraper"])   

with tab1:
    st.header("𝕏 Twitter Scraper")
    twitter_query = st.text_input("Enter Twitter search query [comma separated for multiple queries]")
    twitter_count = st.number_input("Number of tweets to scrape", min_value=1, max_value=5, value=3)
    st.info("Due to extend use of this feature, we have limited max 5 post (per scrap) for now. Please contact [abhishtchouhan@gmail.com] for access.", icon="⚠️")

    if st.button("Run Twitter Scraper"):
        with st.spinner("Scraping Twitter..."):
            twitter_data = get_twitter_data({
                "query": twitter_query,
                "max_item": twitter_count
            })
        if not twitter_data:
            st.error("No data found. Please try again.")
        else:
            st.success(f"Scraped {len(twitter_data)} tweets")
            st.dataframe(twitter_data)

            st.write(twitter_data)

    
    # if not st.session_state.twitter_data:
    #     st.subheader("Twitter Data")
        
    #     # Visualize Twitter data
    #     fig = px.histogram(st.session_state.twitter_data, x='created_at', title='Tweet Frequency Over Time')
    #     st.plotly_chart(fig)

with tab2:
    st.header("Reddit Scraper")
    subreddit = st.text_input("Enter subreddit name")
    reddit_limit = st.number_input("Number of posts to scrape", min_value=5, max_value=50, value=50)
    
    if st.button("Run Reddit Scraper"):
        if not subreddit:
            st.error("Please enter a subreddit name")
        
        if len(subreddit) > 0:
            with st.spinner("Scraping Reddit..."):
                st.session_state.reddit_data = generate_sample_reddit_data(subreddit, reddit_limit)
            st.success(f"Scraped {len(st.session_state.reddit_data)} Reddit posts")
    
        if not st.session_state.reddit_data.empty:
            st.subheader("Reddit Data")
            st.dataframe(st.session_state.reddit_data)
            
            # Visualize Reddit data
            fig = px.scatter(st.session_state.reddit_data, x='created_utc', y='score', 
                            size='num_comments', hover_data=['title'], 
                            title='Reddit Post Scores Over Time')
            st.plotly_chart(fig)

with tab3:
    st.header("🌐 Website Scraper & Crawler")
    rss_url = st.text_input("Enter URL")
    
    if st.button("Run Web Scraper"):
        with st.spinner("Scraping RSS Feed..."):
            st.session_state.rss_data = generate_sample_rss_data(rss_url)
        st.success(f"Scraped {len(st.session_state.rss_data)} RSS Feed entries")
    
    if not st.session_state.rss_data.empty:
        st.subheader("RSS Feed Data")
        st.dataframe(st.session_state.rss_data)
        
        # Visualize RSS data
        fig = px.timeline(st.session_state.rss_data, x_start='published', y='title', 
                          title='RSS Feed Timeline')
        st.plotly_chart(fig)

with tab4:
    st.header("RSS Feed Scraper")

    # RSS Feed Options
    rss_feed_select = st.multiselect("Select RSS Feed", ["Hacker News", "TechCrunch", "The Verge"])
    data_respones = []
    if st.button("Run RSS Feed Scrap"):
        with st.spinner("Scraping RSS Feed..."):
            data_respones = get_rss_feed({})
        st.success(f"Scraped {len(data_respones)} RSS Feeds")
        flag = True
    
    ## Let the user download the data
    # if st.button("Download RSS Feed Data"):
    #     st.markdown(get_rss_feed({}), unsafe_allow_html=True)
        
    st.write(data_respones)

    with tab5:
        st.header("Screen-Shot Scraper")

        st.info("Due to extend use of this feature, we have disabled it for now. Please contact [abhishtchouhan@gmail.com] for access.", icon="⚠️")
        
        input_url = st.text_input("Enter URL to take a screenshot")

        if st.button("Take Screenshot", disabled=True):

            # Loader of 5 seconds
            with st.spinner("Taking screenshot..."):
                time.sleep(5)
                st.write("Screenshot taken successfully!")
                

            st.write(f"Screenshot of {input_url}")
            st.image("https://api.pikwy.com/web/66fa71917715c646915fed04.png", caption="Screenshot", use_column_width=True)

# Footer
st.markdown("---")
st.markdown("Cyber News Feed Scraper - For Intelligence Agency Use")