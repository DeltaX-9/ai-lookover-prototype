import datetime
import time
import streamlit as st
from streamlit_javascript import st_javascript
from routes.component.search_card import render_search_card
from routes.helper.input_filter import search_page_config, sample_data
from api.backend import search_api
from routes.component.header import render_header

st.set_page_config(page_title="Real Time Search", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS
CUSTOM_CSS = """
    <style>
        body {
            color: #f5f5f5;
            background-color: #000000;
        }
        .stTextArea > div > div > input {
            background-color: #000000;
            color: #f5f5f5;
            border: 1px solid #ccc;
        }
        .stButton > button {
            background-color: #000000;
            color: #f5f5f5;
            border: 1px solid #ccc;
            transition: background-color 0.3s, color 0.3s;
            border-radius: 5px;
        }
        .stButton > button:hover {
            background-color: #ffffff;
            color: #000000;
        }
        .popular-search {
            font-size: 14px;
            display: inline-block;
            background-color: #000000;
            color: #f5f5f5;
            padding: 8px;
            margin: 5px;
            border-radius: 5px;
            border: 1px solid #ccc;
            cursor: pointer;
            max-width: 40%;
        }
        .popular-search:hover {
            background-color: #ffffff;
            color: #000000;
        }
        
        /* Card View Styles */
        .card {
            background-color: #1e1e1e;
            border-radius: 8px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            margin-bottom: 20px;
            overflow: hidden;
            transition: transform 0.3s ease;
        }
        .card:hover {
            transform: translateY(-5px);
        }
        .card-header {
            background-color: #2c2c2c;
            color: #f5f5f5;
            padding: 15px;
        }
        .card-header h3 {
            margin: 0;
            font-size: 18px;
        }
        .card-header .date {
            font-size: 12px;
            opacity: 0.8;
        }
        .card-body {
            padding: 15px;
        }
        .card-body p {
            margin: 0 0 15px 0;
            font-size: 14px;
            color: #cccccc;
        }
        .metadata {
            font-size: 12px;
            color: #999999;
        }
        .metadata span {
            margin-right: 15px;
        }
        .card-footer {
            background-color: #2c2c2c;
            padding: 10px 15px;
            text-align: right;
        }
        .view-details {
            color: #4285f4;
            text-decoration: none;
            font-weight: bold;
            font-size: 14px;
        }
        .view-details:hover {
            text-decoration: underline;
        }
        .recent-search-button {
            background-color: transparent;
            border: none;
            color: #4285f4;
            padding: 2px 5px;
            font-size: 12px;
            cursor: pointer;
            margin: 2px;
        }
        .recent-search-button:hover {
            text-decoration: underline;
        }

        .recent-search-button {
            background-color: #1e1e1e;
            color: #4285f4;
            border: 1px solid #333;
            border-radius: 15px;
            padding: 5px 12px;
            font-size: 12px;
            cursor: pointer;
            transition: all 0.3s ease;
            margin: 2px;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
            max-width: 200px;
        }

        .recent-search-button:hover {
            background-color: #2c2c2c;
            border-color: #4285f4;
        }

        .recent-searches-container {
            display: flex;
            flex-wrap: wrap;
            gap: 5px;
            margin-top: 10px;
            margin-bottom: 15px;
        }
    </style>

    <script>
    function viewDetails(id) {
        window.parent.postMessage({type: 'streamlit:setComponentValue', value: id}, '*');
    }
    </script>
"""

# Popular searches data
POPULAR_SEARCHES = [
    "A short article about the early days of Google",
    "Start ups working on genetic sequencing",
    "Similar to https://waitbutwhy.com",
    "Samsung earnings report",
    "Abstract: The dominant sequence transduction models are based on complex recurrent or convolutional neural networks in an encoder-decoder configuration. The best performing models also connect the encoder and decoder through an attention mechanism. We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely..."
]

def truncate_search(search, max_length=150):
    """Truncate long search strings and add ellipsis"""
    return search if len(search) <= max_length else search[:max_length] + "..."

def display_popular_searches():
    """Display popular searches in a grid layout"""
    st.markdown("<h5 style='color: #bfbfbf; margin-top: 40px;'>POPULAR SEARCHES</h5>", unsafe_allow_html=True)
    
    # Display popular searches in rows
    for i in range(0, len(POPULAR_SEARCHES), 2):
        row_searches = POPULAR_SEARCHES[i:i+2]
        popular_searches_html = "".join([
            f"<span class='popular-search' onclick='setSearchQuery(`{search}`)'>{truncate_search(search)}</span>"
            for search in row_searches
        ])
        st.markdown(f"<div>{popular_searches_html}</div>", unsafe_allow_html=True)

    # Add JavaScript to handle clicks
    st.markdown("""
        <script>
        function setSearchQuery(query) {
            // Update the search input value
            document.querySelector('.stTextArea textarea').value = query;
            // Trigger the search button click
            document.querySelector('.stButton button').click();
        }
        </script>
    """, unsafe_allow_html=True)

def init_session_state():
    """Initialize session state variables"""
    if 'search_history' not in st.session_state:
        st.session_state.search_history = []
    if 'search_config' not in st.session_state:
        st.session_state.search_config = {
            "search_type": "Neural",
            "summary": True,
            "num_results": 2,
            "use_autoprompt": True,
            "category": "News",
            "start_published_date": datetime.datetime.now() - datetime.timedelta(days=30),
            "end_published_date": datetime.datetime.now()
        }
    if 'search_results' not in st.session_state:
        st.session_state.search_results = None
    if 'query' not in st.session_state:
        st.session_state.query = ""

def update_search_config():
    """Update search configuration based on user inputs"""
    st.session_state.search_config.update({
        "search_type": st.session_state.search_type,
        "summary": st.session_state.summary,
        "num_results": st.session_state.num_results,
        "use_autoprompt": st.session_state.use_autoprompt,
        "category": st.session_state.category,
        "start_published_date": st.session_state.start_published_date,
        "end_published_date": st.session_state.end_published_date
    })

def perform_search():
    """Execute search and update results in session state"""
    if st.session_state.query.strip():
        with st.spinner('Searching...'):
            search_input = search_page_config({
                **st.session_state.search_config,
                "query": st.session_state.query
            })
            results = search_api(search_input)
            st.session_state.search_results = results
            
            # Add to search history if it's a new search
            if st.session_state.query not in st.session_state.search_history:
                st.session_state.search_history.insert(0, st.session_state.query)
                st.session_state.search_history = st.session_state.search_history[:5]  # Keep last 5 searches

def handle_search_click():
    """Handle search button click"""
    perform_search()
    
def handle_popular_search_click(query):
    """Handle popular search item click"""
    st.session_state.query = query
    perform_search()

# Page configuration
init_session_state()

# Apply custom CSS
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

render_header("Search Engine")

# Title and subtitle
st.markdown("<h1 style='color: #F5F5F5'>Real-Time Search | The Cyber Threats, <span style='color: #4285f4;'>Organized</span></h1>", unsafe_allow_html=True)
st.markdown("We search & scrap internet and using embeddings to understand meaning. [Learn more](#)")

# Layout
col1, col2 = st.columns([3, 1])

with col2:
    with st.expander(label="Advanced Search Filter", expanded=True):
        # Search configuration inputs
        st.selectbox(
            "Search Type",
            options=["Neural", "Keyword", "Auto"],
            index=0,
            key="search_type",
            on_change=update_search_config
        )
        st.caption("Neural search uses embeddings to understand meaning. Keyword search uses exact match. Auto search uses a combination of both.")

        col3, col4 = st.columns([1, 1])

        with col3:
            st.checkbox(
                "Summary",
                value=True,
                disabled=True,
                key="summary",
                on_change=update_search_config
            )
            st.number_input(
                "Number of Results",
                min_value=1,
                max_value=5,
                value=2,
                key="num_results",
                on_change=update_search_config
            )
            st.caption("Only 5 results are allowed (Testing)")
            st.date_input(
                "Start Published Date",
                value=datetime.datetime.now() - datetime.timedelta(days=30),
                key="start_published_date",
                on_change=update_search_config
            )

        with col4:
            st.checkbox(
                "Use AutoPrompt",
                value=True,
                key="use_autoprompt",
                on_change=update_search_config
            )
            st.selectbox(
                "Category",
                options=["News", "Tweet", "Research Paper"],
                index=0,
                key="category",
                on_change=update_search_config
            )
            st.caption("Return results that matches an entity.")
            st.date_input(
                "End Published Date",
                value=datetime.datetime.now(),
                key="end_published_date",
                on_change=update_search_config
            )

# Update the search and history section in col1:
with col1:
    # Search input with persistent value
    st.text_area(
        "Query Box",
        placeholder="Try a search or paste a link to find similar",
        key="query",
        label_visibility="hidden",
        value=st.session_state.query
    )
    
    # Search button and recent searches in a more streamlined layout
    if st.button("SEARCH", key="search_button", use_container_width=True):
        handle_search_click()
    
    # Display recent searches in a horizontal layout using markdown
    if st.session_state.search_history:
        st.markdown("<div style='margin-top: 10px;'>", unsafe_allow_html=True)
        st.caption("Recent searches:")
        recent_searches_html = "".join([
            f"""<button 
                class='recent-search-button' 
                onclick='document.querySelector(".stTextArea textarea").value = "{hist_query}"; document.querySelector(".stButton button").click();'
                style='margin-right: 10px;'>
                🔄 {truncate_search(hist_query, 30)}
            </button>"""
            for hist_query in st.session_state.search_history
        ])
        st.markdown(f"<div style='display: flex; flex-wrap: wrap; gap: 5px;'>{recent_searches_html}</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # Display results or popular searches
    if st.session_state.search_results:
        for item in st.session_state.search_results["results"]:
            st.markdown(
                render_search_card(
                    id=item['id'],
                    title=item.get('title', 'Untitled'),
                    text=item.get('text', 'No content available'),
                    summary=item.get('summary', 'No summary available'),
                    url=item.get('url', 'Unknown source'),
                    author=item.get('author', 'Unknown'),
                    publish_date=item.get('publishedDate', 'Unknown')
                ),
                unsafe_allow_html=True
            )
    else:
        display_popular_searches()
