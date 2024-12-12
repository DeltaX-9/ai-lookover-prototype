import streamlit as st
import re
import pandas as pd
from datetime import datetime
import json
from api.otx_alien import get_ioc_data
import plotly.express as px
import plotly.graph_objects as go


import os
# import google.generativeai as genai
# import streamlit as st
# genai.configure(api_key="AIzaSyDyT9WtqozNjKsGi-4hZiy-lwoGFoNTTAY")

# # Create the model
# generation_config = {
#   "temperature": 1,
#   "top_p": 0.95,
#   "top_k": 40,
#   "max_output_tokens": 8192,
#   "response_mime_type": "text/plain",
# }

# model = genai.GenerativeModel(
#   model_name="gemini-1.5-flash",
#   generation_config=generation_config,
#   system_instruction="Youre a cyber security analyst expert and your task  is to summarize the IOC theat actor data.",
# )





# Custom CSS for styling
st.markdown("""
<style>
    .stApp {
        background: black;
        color: #ffffff;
    }
    
    .main-title {
        font-size: 2.5rem;
        color: #00ff88;
        text-align: center;
        padding: 2rem 0;
        text-shadow: 0 0 10px rgba(0,255,136,0.3);
    }
    
    .section-title {
        color: #00ff88;
        border-bottom: 1px solid #00ff88;
        padding-bottom: 10px;
        margin-bottom: 20px;
    }
    
    .search-section {
        background-color: rgba(255,255,255,0.1);
        border-radius: 10px;
        padding: 20px;
        margin: 20px 0;
        border: 1px solid rgba(0,255,136,0.3);
    }
    
    .info-card {
        background-color: rgba(255,255,255,0.1);
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
        border: 1px solid rgba(0,255,136,0.3);
    }
    
    .metric-card {
        background-color: rgba(255,255,255,0.05);
        border-radius: 5px;
        padding: 10px;
        margin: 5px 0;
    }
    
    .alert-info {
        background-color: rgba(0,123,255,0.1);
        border: 1px solid rgba(0,123,255,0.3);
        border-radius: 5px;
        padding: 10px;
        margin: 10px 0;
    }
    
    .alert-warning {
        background-color: rgba(255,193,7,0.1);
        border: 1px solid rgba(255,193,7,0.3);
        border-radius: 5px;
        padding: 10px;
        margin: 10px 0;
    }
    
    .search-result {
        margin-top: 30px;
    }
            
    .stButton>button {
            color: black;
    }
</style>
""", unsafe_allow_html=True)

# IOC patterns
IOC_PATTERNS = {
    'ip': r'^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$',
    'domain': r'^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$',
    'url': r'^https?:\/\/(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&//=]*)$',
    'md5': r'^[a-fA-F0-9]{32}$',
    'sha1': r'^[a-fA-F0-9]{40}$',
    'sha256': r'^[a-fA-F0-9]{64}$',
    'email': r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
}

def validate_ioc(ioc, ioc_type):
    """Validate IOC against its type pattern"""
    pattern = IOC_PATTERNS.get(ioc_type)
    if pattern and re.match(pattern, ioc):
        return True
    return False

def load_json_data(file_path="paste.txt"):
    """Load and parse JSON data"""
    try:
        with open(file_path, 'r') as file:
            return json.load(file)
    except Exception as e:
        st.error(f"Error loading JSON data: {str(e)}")
        return None

def load_and_process_timeline_data(data):
    """Process data for timeline visualization"""
    # Process Passive DNS data
    passive_dns_records = []
    if 'passive_dns' in data and 'passive_dns' in data['passive_dns']:
        for record in data['passive_dns']['passive_dns']:
            passive_dns_records.append({
                'timestamp': record['first'],
                'event_type': 'DNS Record Added',
                'hostname': record['hostname'],
                'record_type': record['record_type'],
                'details': f"DNS {record['record_type']} record for {record['hostname']}"
            })
            
            if record['first'] != record['last']:
                passive_dns_records.append({
                    'timestamp': record['last'],
                    'event_type': 'DNS Record Last Seen',
                    'hostname': record['hostname'],
                    'record_type': record['record_type'],
                    'details': f"Last seen DNS {record['record_type']} record for {record['hostname']}"
                })
    
    # Process URL data
    url_records = []
    if 'url_list' in data and 'url_list' in data['url_list']:
        for url in data['url_list']['url_list']:
            url_records.append({
                'timestamp': url['date'],
                'event_type': 'URL Scan',
                'hostname': url['hostname'],
                'record_type': 'URL',
                'details': f"URL Scan: {url['url']} (HTTP Code: {url['httpcode']})"
            })
    
    # Combine all records
    all_records = passive_dns_records + url_records
    
    # Convert to DataFrame
    df = pd.DataFrame(all_records)
    if not df.empty:
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values('timestamp')
    
    return df

def create_timeline_visualization(df):
    """Create timeline visualization using Plotly"""
    if df.empty:
        return None
        
    fig = px.scatter(df, 
                    x='timestamp', 
                    y='event_type',
                    color='record_type',
                    hover_data=['hostname', 'details'],
                    title='IP Address Activity Timeline',
                    height=600)

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Event Type",
        showlegend=True,
        hovermode='closest',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white')
    )
    
    fig.update_xaxes(rangeslider_visible=True,
                     gridcolor='rgba(128,128,128,0.2)',
                     zerolinecolor='rgba(128,128,128,0.2)')
    
    fig.update_yaxes(gridcolor='rgba(128,128,128,0.2)',
                     zerolinecolor='rgba(128,128,128,0.2)')
    
    return fig

def create_activity_heatmap(df):
    """Create activity heatmap visualization"""
    if df.empty:
        return None
        
    df['date'] = df['timestamp'].dt.date
    daily_activity = df.groupby('date').size().reset_index()
    daily_activity.columns = ['date', 'count']
    
    fig = go.Figure(data=go.Heatmap(
        x=daily_activity['date'],
        y=['Activity'],
        z=[daily_activity['count']],
        colorscale='Viridis'
    ))
    
    fig.update_layout(
        title='Daily Activity Heatmap',
        xaxis_title='Date',
        yaxis_title='',
        height=200,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white')
    )
    
    return fig

def display_timeline_statistics(df):
    """Display timeline statistics"""
    if df.empty:
        st.info("No timeline data available for analysis")
        return
        
    st.markdown('<h2 class="section-title">Activity Statistics</h2>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.metric("Total Events", len(df))
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.metric("Unique Hostnames", df['hostname'].nunique())
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.metric("Date Range", f"{df['timestamp'].min().date()} to {df['timestamp'].max().date()}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Event type breakdown
    st.markdown('<h3 class="section-title">Event Type Breakdown</h3>', unsafe_allow_html=True)
    event_breakdown = df['event_type'].value_counts()
    st.bar_chart(event_breakdown, use_container_width=True)

def display_timeline_analysis(data):
    """Display complete timeline analysis section"""
    st.markdown('<h2 class="section-title">Timeline Analysis</h2>', unsafe_allow_html=True)
    
    # Process data
    df = load_and_process_timeline_data(data)
    
    if df.empty:
        st.info("No timeline data available for analysis")
        return
    
    # Display statistics
    display_timeline_statistics(df)
    
    # Create and display timeline
    st.markdown('<h3 class="section-title">Interactive Timeline</h3>', unsafe_allow_html=True)
    timeline_fig = create_timeline_visualization(df)
    if timeline_fig:
        st.plotly_chart(timeline_fig, use_container_width=True)
    
    # Create and display heatmap
    st.markdown('<h3 class="section-title">Activity Heatmap</h3>', unsafe_allow_html=True)
    heatmap_fig = create_activity_heatmap(df)
    if heatmap_fig:
        st.plotly_chart(heatmap_fig, use_container_width=True)
    
    # Display detailed events table
    st.markdown('<h3 class="section-title">Detailed Events</h3>', unsafe_allow_html=True)
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    st.dataframe(
        df.sort_values('timestamp', ascending=False)
        [['timestamp', 'event_type', 'hostname', 'details']]
        .reset_index(drop=True),
        use_container_width=True
    )
    st.markdown('</div>', unsafe_allow_html=True)


def display_general_info(data):
    """Display general information section"""
    if 'general' in data:
        st.markdown('<h2 class="section-title">General Information</h2>', unsafe_allow_html=True)
        
        with st.expander("Basic Details", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown('<div class="info-card">', unsafe_allow_html=True)
                st.write("**Indicator Type:**", data['general'].get('type_title', 'N/A'))
                st.write("**Indicator Value:**", data['general'].get('indicator', 'N/A'))
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col2:
                st.markdown('<div class="info-card">', unsafe_allow_html=True)
                if 'validation' in data['general']:
                    for validation in data['general']['validation']:
                        st.write("**Validation Status:**", validation.get('message', 'N/A'))
                st.markdown('</div>', unsafe_allow_html=True)

def display_geo_info(data):
    """Display geographical information"""
    if 'geo' in data and data['geo']:
        st.markdown('<h2 class="section-title">Geographical Information</h2>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown('<div class="info-card">', unsafe_allow_html=True)
            st.write("**Country:**", data['geo'].get('country_name', 'N/A'))
            st.write("**City:**", data['geo'].get('city', 'N/A'))
            st.write("**Region:**", data['geo'].get('region', 'N/A'))
            st.markdown('</div>', unsafe_allow_html=True)
            
        with col2:
            st.markdown('<div class="info-card">', unsafe_allow_html=True)
            st.write("**ASN:**", data['geo'].get('asn', 'N/A'))
            st.write("**Latitude:**", data['geo'].get('latitude', 'N/A'))
            st.write("**Longitude:**", data['geo'].get('longitude', 'N/A'))
            st.markdown('</div>', unsafe_allow_html=True)
            
        with col3:
            st.markdown('<div class="info-card">', unsafe_allow_html=True)
            st.write("**Postal Code:**", data['geo'].get('postal_code', 'N/A'))
            st.write("**Continent:**", data['geo'].get('continent_code', 'N/A'))
            st.write("**Accuracy Radius:**", data['geo'].get('accuracy_radius', 'N/A'))
            st.markdown('</div>', unsafe_allow_html=True)

def display_url_list(data):
    """Display URL information"""
    if 'url_list' in data and 'url_list' in data['url_list']:
        st.markdown('<h2 class="section-title">Associated URLs</h2>', unsafe_allow_html=True)
        
        urls_data = []
        for url_entry in data['url_list']['url_list']:
            urls_data.append({
                'URL': url_entry.get('url', 'N/A'),
                'Last Seen': url_entry.get('date', 'N/A'),
                'HTTP Code': url_entry.get('httpcode', 'N/A'),
                'IP': url_entry.get('result', {}).get('urlworker', {}).get('ip', 'N/A')
            })
        
        if urls_data:
            df = pd.DataFrame(urls_data)
            st.dataframe(df, use_container_width=True)

def display_passive_dns(data):
    """Display passive DNS information"""
    if 'passive_dns' in data and 'passive_dns' in data['passive_dns']:
        st.markdown('<h2 class="section-title">Passive DNS Records</h2>', unsafe_allow_html=True)
        
        dns_data = []
        for dns_entry in data['passive_dns']['passive_dns']:
            dns_data.append({
                'Record Type': dns_entry.get('record_type', 'N/A'),
                'Address': dns_entry.get('address', 'N/A'),
                'First Seen': dns_entry.get('first', 'N/A'),
                'Last Seen': dns_entry.get('last', 'N/A'),
                'Hostname': dns_entry.get('hostname', 'N/A')
            })
        
        if dns_data:
            df = pd.DataFrame(dns_data)
            st.dataframe(df, use_container_width=True)

def display_malware_info(data):
    """Display malware information"""
    if 'malware' in data and 'data' in data['malware']:
        st.markdown('<h2 class="section-title">Malware Analysis</h2>', unsafe_allow_html=True)
        
        if data['malware']['data']:
            malware_data = []
            for malware_entry in data['malware']['data']:
                malware_data.append({
                    'Hash': malware_entry.get('hash', 'N/A'),
                    'Date': malware_entry.get('date', 'N/A')
                })
            
            df = pd.DataFrame(malware_data)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No malware data available")

def display_search_interface():
    """Display search interface"""
    st.markdown('<div class="search-section">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        ioc_input = st.text_input(
            "Enter IOC:", 
            placeholder="Enter IP, Domain, Hash, or URL...",
            key="ioc_input"
        )
    
    with col2:
        ioc_type = st.selectbox(
            "IOC Type:",
            list(IOC_PATTERNS.keys()),
            key="ioc_type   "
        )
    
    search_button = st.button("Analyze IOC", type="primary", key="search_button")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    return ioc_input, ioc_type, search_button

def display_ip_general_info(data):
    """Display IP specific general information"""
    if 'general' in data:
        st.markdown('<h2 class="section-title">IP Information</h2>', unsafe_allow_html=True)
        
        with st.expander("Basic Details", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown('<div class="info-card">', unsafe_allow_html=True)
                st.write("**IP Address:**", data['general'].get('indicator', 'N/A'))
                st.write("**Type:**", data['general'].get('type_title', 'N/A'))
                st.write("**ASN:**", data['general'].get('asn', 'N/A'))
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col2:
                st.markdown('<div class="info-card">', unsafe_allow_html=True)
                pulse_info = data['general'].get('pulse_info', {})
                st.write("**Pulse Count:**", pulse_info.get('count', 0))
                st.write("**Reputation Score:**", data.get('reputation', {}).get('reputation', 'N/A'))
                validation = "Validated" if data['general'].get('validation') else "No validation data"
                st.write("**Validation Status:**", validation)
                st.markdown('</div>', unsafe_allow_html=True)

def display_ip_pulses(data):
    """Display IP pulses information"""
    if 'general' in data and 'pulse_info' in data['general'] and data['general']['pulse_info'].get('pulses'):
        st.markdown('<h2 class="section-title">Threat Intelligence Pulses</h2>', unsafe_allow_html=True)
        
        pulses = data['general']['pulse_info']['pulses']
        pulse_data = []
        
        for pulse in pulses:
            pulse_data.append({
                'Name': pulse.get('name', 'N/A'),
                'Created': pulse.get('created', 'N/A'),
                'Modified': pulse.get('modified', 'N/A'),
                'TLP': pulse.get('TLP', 'N/A'),
                'Author': pulse.get('author', {}).get('username', 'N/A')
            })
        
        if pulse_data:
            df = pd.DataFrame(pulse_data)
            st.dataframe(df, use_container_width=True)

def display_ip_passive_dns(data):
    """Display passive DNS information for IP"""
    if 'passive_dns' in data and 'passive_dns' in data['passive_dns']:
        st.markdown('<h2 class="section-title">Passive DNS Records</h2>', unsafe_allow_html=True)
        
        dns_data = []
        for dns_entry in data['passive_dns']['passive_dns']:
            dns_data.append({
                'Hostname': dns_entry.get('hostname', 'N/A'),
                'Record Type': dns_entry.get('record_type', 'N/A'),
                'First Seen': dns_entry.get('first', 'N/A'),
                'Last Seen': dns_entry.get('last', 'N/A'),
                'ASN': dns_entry.get('asn', 'N/A')
            })
        
        if dns_data:
            df = pd.DataFrame(dns_data)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No passive DNS records available")

def display_hash_basic_info(data):
    """Display basic hash information"""
    if 'general' in data:
        st.markdown('<h2 class="section-title">Hash Information</h2>', unsafe_allow_html=True)
        
        with st.expander("Basic Details", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown('<div class="info-card">', unsafe_allow_html=True)
                st.write("**Hash Value:**", data['general'].get('indicator', 'N/A'))
                st.write("**Type:**", data['general'].get('type_title', 'N/A'))
                pulse_info = data['general'].get('pulse_info', {})
                st.write("**Number of Reports:**", pulse_info.get('count', 0))
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col2:
                if 'analysis' in data and 'analysis' in data['analysis']:
                    analysis = data['analysis']['analysis']
                    st.markdown('<div class="info-card">', unsafe_allow_html=True)
                    st.write("**File Class:**", analysis.get('info', {}).get('results', {}).get('file_class', 'N/A'))
                    st.write("**File Type:**", analysis.get('info', {}).get('results', {}).get('file_type', 'N/A'))
                    st.write("**File Size:**", analysis.get('info', {}).get('results', {}).get('filesize', 'N/A'))
                    st.markdown('</div>', unsafe_allow_html=True)

def display_hash_analysis_details(data):
    """Display detailed hash analysis information"""
    if 'analysis' in data and 'analysis' in data['analysis']:
        analysis = data['analysis']['analysis']
        
        st.markdown('<h2 class="section-title">Analysis Details</h2>', unsafe_allow_html=True)
        
        # Display plugins analysis results
        if 'plugins' in analysis:
            plugins = analysis['plugins']
            
            # Malware Detection Results
            col1, col2 = st.columns(2)
            with col1:
                st.markdown('<div class="info-card">', unsafe_allow_html=True)
                st.subheader("Malware Detection")
                
                if 'clamav' in plugins:
                    st.write("**ClamAV:**", plugins['clamav'].get('results', {}).get('detection', 'N/A'))
                if 'avg' in plugins:
                    st.write("**AVG:**", plugins['avg'].get('results', {}).get('detection', 'N/A'))
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col2:
                if 'exiftool' in plugins:
                    st.markdown('<div class="info-card">', unsafe_allow_html=True)
                    st.subheader("File Properties")
                    exif_results = plugins['exiftool'].get('results', {})
                    st.write("**File Type:**", exif_results.get('MIME_Type', 'N/A'))
                    st.write("**Timestamp:**", exif_results.get('Time_Stamp', 'N/A'))
                    st.write("**Machine Type:**", exif_results.get('Machine_Type', 'N/A'))
                    st.markdown('</div>', unsafe_allow_html=True)

            # PE Information if available
            if 'pe32info' in plugins:
                st.markdown('<div class="info-card">', unsafe_allow_html=True)
                st.subheader("PE File Analysis")
                pe_info = plugins['pe32info'].get('results', {})
                
                # Show sections information
                if 'sections' in pe_info:
                    sections_data = []
                    for section in pe_info['sections']:
                        sections_data.append({
                            'Name': section.get('Name', 'N/A'),
                            'Virtual Size': section.get('Misc_VirtualSize', 'N/A'),
                            'Raw Data Size': section.get('SizeOfRawData', 'N/A'),
                            'Virtual Address': section.get('VirtualAddress', 'N/A')
                        })
                    if sections_data:
                        st.write("**PE Sections:**")
                        st.dataframe(pd.DataFrame(sections_data))
                
                # Show packers if detected
                if 'packers' in pe_info:
                    st.write("**Detected Packers:**", ", ".join(pe_info['packers']))
                
                st.markdown('</div>', unsafe_allow_html=True)

def display_hash_threat_intel(data):
    """Display threat intelligence information for hash"""
    if 'general' in data and 'pulse_info' in data['general']:
        pulse_info = data['general']['pulse_info']
        
        st.markdown('<h2 class="section-title">Threat Intelligence</h2>', unsafe_allow_html=True)
        
        if 'pulses' in pulse_info:
            st.markdown('<div class="info-card">', unsafe_allow_html=True)
            for pulse in pulse_info['pulses']:
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.subheader(pulse.get('name', 'N/A'))
                    if pulse.get('description'):
                        st.write(pulse['description'])
                with col2:
                    st.write("**Created:**", pulse.get('created', 'N/A').split('T')[0])
                    st.write("**Modified:**", pulse.get('modified', 'N/A').split('T')[0])
                
                # Display additional details
                if pulse.get('malware_families'):
                    st.write("**Malware Families:**", ', '.join([mw['display_name'] for mw in pulse['malware_families']]))
                if pulse.get('attack_ids'):
                    st.write("**MITRE ATT&CK:**", ', '.join([attack['display_name'] for attack in pulse['attack_ids']]))
                if pulse.get('tags'):
                    st.write("**Tags:**", ', '.join(pulse['tags']))
                
                st.markdown("---")
            st.markdown('</div>', unsafe_allow_html=True)


st.markdown('<h1 class="main-title">🔍 IOC Analyzer</h1>', unsafe_allow_html=True)

# Initialize session state for search results
if 'search_performed' not in st.session_state:
    st.session_state.search_performed = False

# Display search interface
ioc_input, ioc_type, search_button = display_search_interface()




# Handle search
if search_button and ioc_input:
    if validate_ioc(ioc_input, ioc_type):
        st.session_state.search_performed = True

        # chat_session = model.start_chat(
        #     history=[
        #         {
        #         "role": "model",
        #         "parts": [
        #             f"{ioc_input}",
        #         ],
        #         }
        #     ]
        # )



        
        
        # If it's a domain search, display the domain visualization
        if ioc_type == "domain":
            data = get_ioc_data(ioc_type, ioc_input)

                      


            if data:
                # with st.expander("Summary"):
                #     response = chat_session.send_message("Summerize the Cyber Attack with infrastructure & sector its impacting with weights")
                # st.write(response) 
                st.markdown('<div class="search-result">', unsafe_allow_html=True)
                
                # Display success message
                st.success(f"Valid {ioc_type} IOC detected: {ioc_input}")
                
                # Display all sections
                display_general_info(data)
                display_geo_info(data)
                display_url_list(data)
                display_passive_dns(data)
                display_malware_info(data)
                
                # Add export functionality
                if st.button("Export Analysis Report"):
                    st.download_button(
                        label="Download JSON",
                        data=json.dumps(data, indent=2),
                        file_name="ioc_analysis_report.json",
                        mime="application/json"
                    )
                
                st.markdown('</div>', unsafe_allow_html=True)

        elif ioc_type == "ip":
                data = get_ioc_data(ioc_type, ioc_input)
                if data:
                    # with st.expander("Summary"):
                    #     response = chat_session.send_message("Summerize the Cyber Attack with infrastructure & sector its impacting with weights")
                    #     st.write(response) 
                    # Display success message
                    st.success(f"Valid {ioc_type} detected: {ioc_input}")
                    
                    # Display IP-specific sections
                    display_ip_general_info(data)
                    display_geo_info(data)
                    display_ip_pulses(data)
                    display_ip_passive_dns(data)
                    display_url_list(data)
                    display_malware_info(data)
                    
                    # Display timeline analysis
                    display_timeline_analysis(data)
                    
                    # Add export functionality
                    if st.button("Export Analysis Report"):
                        st.download_button(
                            label="Download JSON",
                            data=json.dumps(data, indent=2),
                            file_name="ip_analysis_report.json",
                            mime="application/json"
                        )
                    
                    st.markdown('</div>', unsafe_allow_html=True)

        elif ioc_type in ["md5", "sha1", "sha256"]:
                data = get_ioc_data(ioc_type, ioc_input)
                if data:
                    # with st.expander("Summary"):
                    #     response = chat_session.send_message("Summerize the Cyber Attack with infrastructure & sector its impacting with weights")
                    #     st.write(response)
                    st.markdown('<div class="search-result">', unsafe_allow_html=True)
                    
                    # Display success message
                    st.success(f"Valid {ioc_type} hash detected: {ioc_input}")
                    
                    # Display hash-specific sections
                    display_hash_basic_info(data)
                    # display_hash_analysis_details(data)
                    # display_hash_threat_intel(data)
                    
                    # Add export functionality
                    if st.button("Export Analysis Report"):
                        st.download_button(
                            label="Download JSON",
                            data=json.dumps(data, indent=2),
                            file_name="hash_analysis_report.json",
                            mime="application/json"
                        )
                    
                    st.markdown('</div>', unsafe_allow_html=True)
        else:
            # For other IOC types, display a placeholder message
            st.info(f"Analysis for {ioc_type} IOCs will be implemented soon!")
    else:
        st.error(f"Invalid {ioc_type} format. Please check your input.")
