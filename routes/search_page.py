from dotenv import load_dotenv
load_dotenv()
import streamlit as st
import typesense
import os


def search_page():
    # Initialize Typesense client
    client = typesense.Client({
        'nodes': [{
            'host': os.getenv('TYPESENSE_HOST'),
            'port': os.getenv('TYPESENSE_PORT'),
            'protocol': os.getenv('TYPESENSE_PROTOCAL')
        }],
        'api_key': os.getenv('TYPESENSE_API_KEY'),
        'connection_timeout_seconds': 2
    })

    st.title("Google-Like Real-Time Search with Typesense")

    # User input for search query
    query = st.text_input("Search for Scraprd Data", "")

    # Live suggestions dropdown
    suggestions = []

    # Fetch suggestions as user types
    if query:
        search_parameters = {
            'q': query,
            'query_by': 'text',
            'per_page': 5  # Limit the number of suggestions
        }
        search_results = client.collections['com-x-post'].documents.search(search_parameters)

        # Extract suggestion titles
        suggestions = [hit['document']['text'][:200] for hit in search_results['hits']]

    # Display suggestions in a dropdown
    selected_suggestion = st.selectbox('Suggestions:', suggestions)

    # Perform the search with the selected suggestion
    if selected_suggestion:
        search_parameters = {
            'q': selected_suggestion,
            'query_by': 'text',
            'sort_by': 'created_at:desc'
        }
        results = client.collections['com-x-post'].documents.search(search_parameters)

        # Display detailed search results
        if results['found'] > 0:
            for hit in results['hits']:
                book = hit['document']
                st.write(f"**Text**: {book['text']}")
                st.write(f"**Source**: {book['@source']}")
                st.write(f"**View Count**: {book['view_count']}")
                st.write(f"**Posted At**: {book['created_at']}")
                st.write(f"**Source**: {book['url']}")
                st.write("---")
        else:
            st.write("No results found.")
