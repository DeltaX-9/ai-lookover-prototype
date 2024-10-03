import datetime
import os
import time
import streamlit as st
st.set_page_config(page_title="Real Time Search", layout="wide", initial_sidebar_state="collapsed")
import streamlit.components.v1 as components
from streamlit_javascript import st_javascript
from routes.component.search_card import render_search_card
from routes.helper.input_filter import search_page_config, sample_data
from api.backend import search_api
from routes.component.header import render_header

render_header("Search Engine")
# Custom CSS
st.markdown("""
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
    </style>

    <script>
    function viewDetails(id) {
        window.parent.postMessage({type: 'streamlit:setComponentValue', value: id}, '*');
    }
    </script>
""", unsafe_allow_html=True)
# Title and subtitle
st.markdown("<h1 style='color: #F5F5F5'>Real-Time Search | The Cyber Threats, <span style='color: #4285f4;'>Organized</span></h1>", unsafe_allow_html=True)
st.markdown("We search & scrap internet and using embeddings to understand meaning. [Learn more](#)")

# Search input and button
col1, col2 = st.columns([3, 1])

serach_config = {}

def create_card_html(item):
    ## print("Item: " , item)
    # date = datetime.datetime.fromisoformat(item['publishedDate'].rstrip('Z')).strftime('%b %d, %Y')
    date = str(item.get('publishedDate', 'Unknown'))    
    return f"""
    <div class="card">
        <div class="card-header">
            <h3>{item.get('title', 'Untitled')[:50]}</h3>
            <span class="date">{date}</span>
        </div>
        <div class="card-body">
            <p>{item.get('text', 'No content available')[:150]}...</p>
            <div class="metadata">
                <span class="author"><i class="fas fa-user"></i> {item.get('author', 'Unknown')}</span>
                <span class="source"><i class="fas fa-globe"></i> {item.get('url', 'Unknown source')[:30]}...</span>
            </div>
        </div>
        <div class="card-footer">
            <a href="#" class="view-details" onclick="viewDetails('{item['id']}'); return false;">View Details</a>
        </div>
    </div>
    """

with col2:
    with st.expander(label="Advanced Search Filter", expanded=True):
        # Dropdown for search type
        serach_config["search_type"] = st.selectbox("Search Type", options=["Neural", "Keyword", "Auto"], index=0)
        st.caption("Neural search uses embeddings to understand meaning. Keyword search uses exact match. Auto search uses a combination of both.")

        # Checkbox for autoprompt

        col3, col4 = st.columns([1, 1])

        with col3:
            # Number input for number of results
            serach_config["summary"] = st.checkbox("Summary", value=True, disabled=True)
            serach_config["num_results"] = st.number_input("Number of Results", min_value=1, max_value=5, value=2  )
            st.caption("Only 5 results are allowed (Testing)")
            serach_config["start_published_date"]  = st.date_input("Start Published Date", value=datetime.datetime.now() - datetime.timedelta(days=30))
        
        with col4:
            # Dropdown for category options
            serach_config["use_autoprompt"] = st.checkbox("Use AutoPrompt", value=True)
            serach_config["category"] = st.selectbox("Category", options=["News", "Tweet", "Research Paper"], index=0)
            st.caption("Return results that matches an entity.")

            serach_config["end_published_date"] = st.date_input("End Published Date", value=datetime.datetime.now())

        st.caption("Filter by the date the result was published")


with col1:
    search_input = st.text_area("Query Box", placeholder="Try a search or paste a link to find similar", key="input", label_visibility="hidden")
    search_button = st.button("SEARCH")


    if search_button:
        with st.spinner('Searching...'):
            time.sleep(2)
            serach_config["query"] = search_input
            serach_input = search_page_config(serach_config)
            # Simulating the data fetching process with a sample function
            result = search_api(serach_input)
            # result = sample_data()
        
        # Once the spinner ends, display the results in card view
        for i, item in enumerate(result["results"]):
            # Render card
            st.markdown(render_search_card(
                id=item['id'],
                title=item.get('title', 'Untitled'),
                text=item.get('text', 'No content available'),
                summary=item.get('summary', 'No summary available'),
                url=item.get('url', 'Unknown source'),
                author=item.get('author', 'Unknown'),
                publish_date=item.get('publishedDate', 'Unknown')   
            ), unsafe_allow_html=True)

    else:
        # Popular searches
        st.markdown("<h5 style='color: #bfbfbf; margin-top: 40px;'>POPULAR SEARCHES</h5>", unsafe_allow_html=True)

        popular_searches = [
            "A short article about the early days of Google",
            "Start ups working on genetic sequencing",
            "Similar to https://waitbutwhy.com",
            "Samsung earnings report",
            "Abstract: The dominant sequence transduction models are based on complex recurrent or convolutional neural networks in an encoder-decoder configuration. The best performing models also connect the encoder and decoder through an attention mechanism. We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely. Experiments on two machine translation tasks show these models to be superior in quality while being more parallelizable and requiring significantly less time to train. Our model achieves 28.4 BLEU on the WMT 2014 English-to-German translation task, improving over the existing best results, including ensembles by over 2 BLEU. On the WMT 2014 English-to-French translation task, our model establishes a new single-model state-of-the-art BLEU score of 41.8 after training for 3.5 days on eight GPUs, a small fraction of the training costs of the best models from the literature. We show that the Transformer generalizes well to other tasks by applying it successfully to English constituency parsing both with large and limited training data."
        ]

        # Truncate long popular searches and add ellipsis
        def truncate_search(search, max_length=150):
            return search if len(search) <= max_length else search[:max_length] + "..."
            
        popular_searches_html = "".join([f"<span class='popular-search'>{truncate_search(search)}</span>" for search in popular_searches[0:3]])
        st.markdown(f"<div>{popular_searches_html}</div>", unsafe_allow_html=True)

        popular_searches_html = "".join([f"<span class='popular-search'>{truncate_search(search)}</span>" for search in popular_searches[2:4]])
        st.markdown(f"<div>{popular_searches_html}</div>", unsafe_allow_html=True)



        popular_searches_html = "".join([
            f"<span class='popular-search'>{truncate_search(search)}</span>" 
            for search in popular_searches[4:5]
        ])
        st.markdown(f"<div>{popular_searches_html}</div>", unsafe_allow_html=True)
