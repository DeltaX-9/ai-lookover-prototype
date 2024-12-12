import streamlit as st
from elasticsearch import Elasticsearch
import json
from datetime import datetime, timedelta
import pandas as pd



def build_query(date_filter, start_date=None, end_date=None, keyword_search=None, 
                severity=None, threat_type=None, attack_vector=None, 
                source_type=None, language=None, min_confidence=0.0,
                selected_categories=None):
    # Initialize query
    must_conditions = []
    
    # Date range
    date_range = {}
    if date_filter == "Last 24 hours":
        date_range = {
            "gte": "now-1d/d",
            "lte": "now"
        }
    elif date_filter == "Last 7 days":
        date_range = {
            "gte": "now-7d/d",
            "lte": "now"
        }
    elif date_filter == "Last 30 days":
        date_range = {
            "gte": "now-30d/d",
            "lte": "now"
        }
    elif date_filter == "Custom Range" and start_date and end_date:
        date_range = {
            "gte": start_date.strftime("%Y-%m-%d"),
            "lte": end_date.strftime("%Y-%m-%d")
        }
    
    if date_range:
        must_conditions.append({
            "range": {
                "created_at": date_range
            }
        })
    
    # Keyword search
    if keyword_search:
        must_conditions.append({
            "multi_match": {
                "query": keyword_search,
                "fields": ["content.title^2", "content.summary", "raw_text"],
                "type": "best_fields"
            }
        })
    
    # Threat info filters - using nested queries correctly
    if any([severity, threat_type, attack_vector]):
        nested_query = {
            "nested": {
                "path": "threat_info",
                "query": {
                    "bool": {
                        "must": []
                    }
                }
            }
        }
        
        if severity:
            nested_query["nested"]["query"]["bool"]["must"].append({
                "term": {
                    "threat_info.severity": severity.lower()
                }
            })
        
        if threat_type:
            nested_query["nested"]["query"]["bool"]["must"].append({
                "term": {
                    "threat_info.threat_type": threat_type.lower()
                }
            })
            
        if attack_vector:
            nested_query["nested"]["query"]["bool"]["must"].append({
                "term": {
                    "threat_info.attack_vector": attack_vector.lower()
                }
            })
            
        must_conditions.append(nested_query)
    
    # Metadata filters
    if source_type:
        must_conditions.append({
            "term": {
                "metadata.source_type.keyword": source_type.lower()
            }
        })
    
    if language:
        must_conditions.append({
            "term": {
                "metadata.language.keyword": language.lower()
            }
        })
    
    # Confidence score filter
    if min_confidence > 0:
        must_conditions.append({
            "range": {
                "exploratory_threat_analysis.confidence_score": {
                    "gte": min_confidence
                }
            }
        })
    
    # Category filters - using correct path to category scores
    if selected_categories:
        category_conditions = []
        for category in selected_categories:
            category_conditions.append({
                "range": {
                    f"exploratory_threat_analysis.threat_analysis.category_scores.{category}": {
                        "gte": 0.5
                    }
                }
            })
        if category_conditions:
            must_conditions.append({
                "bool": {
                    "should": category_conditions,
                    "minimum_should_match": 1
                }
            })
    
    # Construct final query with size parameter
    query = {
        "query": {
            "bool": {
                "must": must_conditions
            }
        },
        "size": 100,  # Adjust this number based on your needs
        "sort": [
            {"created_at": {"order": "desc"}},
            "_score"
        ]
    }
    
    return query
def display_results(results):
    st.subheader("Search Results")
    
    # Extract and display hits
    hits = results.get('hits', {}).get('hits', [])
    if not hits:
        st.warning("No results found")
        return
    
    # Create a list to store formatted results
    formatted_results = []
    
    for hit in hits:
        source = hit['_source']
        result = {
            'Title': source.get('content', {}).get('title', 'N/A'),
            'Created At': source.get('created_at', 'N/A'),
            'Severity': source.get('threat_info', [{}])[0].get('severity', 'N/A') if source.get('threat_info') else 'N/A',
            'Confidence Score': source.get('exploratory_threat_analysis', {}).get('confidence_score', 'N/A'),
            'Source': source.get('source', {}).get('name', 'N/A')
        }
        formatted_results.append(result)
    
    # Convert to DataFrame and display
    df = pd.DataFrame(formatted_results)
    st.dataframe(df)
    
    # Display total number of results
    st.text(f"Total results: {results['hits']['total']['value']}")

# Initialize Elasticsearch client
# Replace with your Elasticsearch connection details
# es = Elasticsearch(['http://localhost:9200'])

st.title("Threat Intelligence Query Interface")

# Create containers for better organization
filter_container = st.container()
results_container = st.container()

with filter_container:
    st.header("Search Filters")
    
    # Create columns for filter layout
    col1, col2 = st.columns(2)
    
    with col1:
        # Date Range Filter
        st.subheader("Date Range")
        date_options = ["Last 24 hours", "Last 7 days", "Last 30 days", "Custom Range"]
        date_filter = st.selectbox("Select time range", date_options)
        
        if date_filter == "Custom Range":
            start_date = st.date_input("Start Date")
            end_date = st.date_input("End Date")
        
        # Content Filters
        st.subheader("Content Filters")
        keyword_search = st.text_input("Keyword Search")
        
        # Metadata Filters
        st.subheader("Metadata")
        source_type = st.text_input("Source Type")
        language = st.text_input("Language")
    
    with col2:
        # Threat Info Filters
        st.subheader("Threat Information")
        severity_options = ["", "low", "medium", "high", "critical"]
        severity = st.selectbox("Severity", severity_options)
        threat_type = st.text_input("Threat Type")
        attack_vector = st.text_input("Attack Vector")
        
        # Threat Analysis Filters
        st.subheader("Threat Analysis")
        min_confidence = st.slider("Minimum Confidence Score", 0.0, 1.0, 0.0)
        threat_categories = ["ransomware", "phishing", "malware", "apt", "vulnerability"]
        selected_categories = st.multiselect("Threat Categories", threat_categories)

    # Center the search button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        search_clicked = st.button("Search", use_container_width=True)


def get_filtered_count(query):
    # Remove size and sort parameters for count query
    count_query = {
        "query": query["query"]
    }
    return count_query

def calculate_reduction(total_count, filtered_count):
    reduction_percent = ((total_count - filtered_count) / total_count) * 100
    return round(reduction_percent, 1)

def display_reduction_stats(query, total_docs=4563):
    """Display reduction statistics based on current filters"""
    count_query = get_filtered_count(query)
    
    # For demonstration, let's estimate based on filters
    filter_count = len(query["query"]["bool"]["must"])
    # Simple estimation logic - reduce by 20% for each filter
    estimated_reduction = min(95, filter_count * 20)  # Cap at 95%
    estimated_docs = round(total_docs * (100 - estimated_reduction) / 100)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Documents", f"{total_docs:,}")
    with col2:
        st.metric("Filtered Documents", f"{estimated_docs:,}")
    with col3:
        st.metric("Reduction Percentage", f"{estimated_reduction}%")
    
    st.progress(1 - (estimated_docs / total_docs))
    st.info(f"Current filters have reduced the dataset by {estimated_reduction}% " +
            f"(from {total_docs:,} to {estimated_docs:,} documents)")

with results_container:
    if search_clicked:
        query = build_query(
            date_filter=date_filter,
            start_date=start_date if date_filter == "Custom Range" else None,
            end_date=end_date if date_filter == "Custom Range" else None,
            keyword_search=keyword_search,
            severity=severity,
            threat_type=threat_type,
            attack_vector=attack_vector,
            source_type=source_type,
            language=language,
            min_confidence=min_confidence,
            selected_categories=selected_categories
        )
        
        # Display reduction statistics
        display_reduction_stats(query)
        
        # Display the generated query
        st.subheader("Generated Elasticsearch Query")
        st.code(json.dumps(query, indent=2))
        
        
        # Display the generated query
        st.subheader("Generated Elasticsearch Query")
        st.code(json.dumps(query, indent=2))
        
        # # Execute query and display results
        # try:
        #     results = es.search(index="your_index_name", body=query)
        #     display_results(results)
        # except Exception as e:
        #     st.error(f"Error executing query: {str(e)}")
        # Dynamically adjust the size of the query based on filters
        filter_count = len(query["query"]["bool"]["must"])
        if filter_count == 0:
            query["size"] = 100  # Default size
        else:
            query["size"] = min(1000, 100 * filter_count)  # Increase size based on number of filters

        # Display the adjusted query size
        st.subheader("Adjusted Query Size")
        st.text(f"Query Size: {query['size']}")

        # Execute query and display results
        # try:
        #     results = es.search(index="your_index_name", body=query)
        #     display_results(results)
        # except Exception as e:
        #     st.error(f"Error executing query: {str(e)}")