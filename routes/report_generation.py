import streamlit as st
import streamlit as st
import pandas as pd
import numpy as np
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO
from routes.component.google_analytics import run_google_analytics

## run_google_analytics()## Report Generation Page
current_theme = "dark"
if current_theme == "light":
    bg_color = "#f0f2f6"    
    text_color = "#000000"
    tab_selected_bg_color = "#d4d4d4"
else:
    bg_color = "#1e2130"
    text_color = "#ffffff"
    tab_selected_bg_color = "#2d324d"


st.markdown(
    f"""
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
        color: #fff;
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
        color: white; /* default color */
    }}

    /* Change color of selected items */
    div[data-baseweb="select"] span {{
        color: black; /* color of selected items */
    }}
    </style>
    """,
    unsafe_allow_html=True
)


st.title("Report Generation")

st.write("Generate reports for the data and analysis.")

def generate_description(graph_type, data):
    descriptions = {
        "incident_trend": f"The {data.get('category', 'selected')} incidents trend shows an average of {data.get('avg_incidents', 0):.2f} incidents per day. The highest number of incidents recorded was {data.get('max_incidents', 0)} on {data.get('max_date', 'an unspecified date')}.",
        "impact_heatmap": f"The sector-based impact heatmap reveals that the {data.get('most_impacted_sector', 'most impacted')} sector is most severely impacted by {data.get('most_common_attack', 'common')} attacks, with an impact score of {data.get('max_impact', 0)}.",
        "severity_timeline": f"The incident severity timeline indicates that {data.get('highest_severity', 'high')} severity incidents peaked at {data.get('max_high_severity', 0)} on {data.get('max_high_date', 'an unspecified date')}. {data.get('most_common_severity', 'Medium')} severity incidents are the most frequent.",
        "correlation_matrix": f"The attack correlation matrix shows a strong correlation of {data.get('max_correlation', 0):.2f} between {' and '.join(data.get('correlated_attacks', ['unknown', 'unknown']))} attacks.",
        "anomaly_detection": f"Anomaly detection identified {data.get('anomaly_count', 0)} significant spikes in incident volume. The largest anomaly occurred on day {data.get('max_anomaly_day', 0)} with {data.get('max_anomaly_value', 0)} incidents.",
        "severity_vs_mitigation": f"The scatter plot of incident severity vs. time to mitigation reveals that {data.get('high_severity_count', 0)} high-severity incidents (severity 5) took an average of {data.get('avg_high_severity_time', 0):.2f} days to mitigate.",
        "word_cloud": f"The incident word cloud highlights '{data.get('most_frequent_word', 'unknown')}' as the most frequently occurring term, appearing {data.get('max_word_freq', 0)} times in incident reports."
    }
    return descriptions.get(graph_type, "No description available for this graph type.")

def create_graph(graph_type):
    fig, ax = plt.subplots(figsize=(10, 6))
    
    if graph_type == "incident_trend":
        dates = pd.date_range(start='2023-01-01', end='2023-12-31', freq='D')
        incidents = np.random.randint(0, 10, size=len(dates))
        ax.plot(dates, incidents)
        ax.set_title("Incident Trend")
        ax.set_xlabel("Date")
        ax.set_ylabel("Number of Incidents")
    elif graph_type == "impact_heatmap":
        sectors = ['Finance', 'Healthcare', 'Government', 'Education', 'Energy']
        attack_types = ['Malware', 'Phishing', 'DDoS', 'Data Breach', 'Ransomware']
        impact_data = np.random.randint(1, 10, size=(len(sectors), len(attack_types)))
        im = ax.imshow(impact_data, cmap='YlOrRd')
        ax.set_xticks(np.arange(len(attack_types)))
        ax.set_yticks(np.arange(len(sectors)))
        ax.set_xticklabels(attack_types)
        ax.set_yticklabels(sectors)
        plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
        ax.set_title("Sector-Based Impact Heatmap")
        fig.colorbar(im)
    # ... implement other graph types similarly ...
    elif graph_type == "severity_timeline":
        dates = pd.date_range(start='2023-01-01', end='2023-12-31', freq='D')
        high = np.random.randint(0, 5, size=len(dates))
        medium = np.random.randint(0, 10, size=len(dates))
        low = np.random.randint(0, 15, size=len(dates))
        ax.stackplot(dates, high, medium, low, labels=['High', 'Medium', 'Low'])
        ax.set_title("Incident Severity Timeline")
        ax.set_xlabel("Date")
        ax.set_ylabel("Number of Incidents")

    elif graph_type == "correlation_matrix":
        attack_types = ['Malware', 'Phishing', 'DDoS', 'Data Breach', 'Ransomware']
        corr_matrix = np.random.rand(5, 5)
        im = ax.imshow(corr_matrix, cmap='coolwarm')
        ax.set_xticks(np.arange(len(attack_types)))
        ax.set_yticks(np.arange(len(attack_types)))
        ax.set_xticklabels(attack_types)
        ax.set_yticklabels(attack_types)
        plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
        ax.set_title("Attack Correlation Matrix")
        fig.colorbar(im)

    elif graph_type == "anomaly_detection":
        days = np.arange(100)
        incidents = np.random.normal(50, 10, 100)
        anomalies = np.random.choice([0, 1], size=100, p=[0.9, 0.1])
        incidents[anomalies == 1] += np.random.randint(30, 50, sum(anomalies))
        ax.plot(days, incidents)
        ax.scatter(days[anomalies == 1], incidents[anomalies == 1], color='red')
        ax.set_title("Anomaly Detection in Incident Volume")
        ax.set_xlabel("Days")
        ax.set_ylabel("Number of Incidents")

    elif graph_type == "severity_vs_mitigation":
        severity = np.random.randint(1, 6, 50)
        time_to_mitigation = np.random.randint(1, 31, 50)
        ax.scatter(severity, time_to_mitigation)
        ax.set_title("Incident Severity vs Time to Mitigation")
        ax.set_xlabel("Severity")
        ax.set_ylabel("Time to Mitigation (days)")

    elif graph_type == "word_cloud":
        words = ['Malware', 'Phishing', 'DDoS', 'Ransomware', 'Breach', 'Vulnerability', 'Exploit', 'Trojan', 'Botnet', 'Spyware']
        word_freq = {word: np.random.randint(10, 100) for word in words}
        wc = WordCloud(width=800, height=400, background_color='white').generate_from_frequencies(word_freq)
        ax.imshow(wc, interpolation='bilinear')
        ax.axis('off')
        ax.set_title("Incident Word Cloud")
    
    return fig


def generate_mock_data(graph_type):
    if graph_type == "incident_trend":
        return {
            "category": "Ransomware",
            "avg_incidents": np.random.uniform(5, 15),
            "max_incidents": np.random.randint(20, 50),
            "max_date": "2023-07-15"
        }
    elif graph_type == "impact_heatmap":
        return {
            "most_impacted_sector": np.random.choice(["Finance", "Healthcare", "Government", "Education", "Energy"]),
            "most_common_attack": np.random.choice(["Malware", "Phishing", "DDoS", "Data Breach", "Ransomware"]),
            "max_impact": np.random.randint(8, 10)
        }
    elif graph_type == "severity_timeline":
        return {
            "highest_severity": "High",
            "max_high_severity": np.random.randint(10, 20),
            "max_high_date": "2023-08-01",
            "most_common_severity": "Medium"
        }
    elif graph_type == "correlation_matrix":
        return {
            "max_correlation": np.random.uniform(0.7, 0.9),
            "correlated_attacks": np.random.choice(["Phishing", "Malware", "Ransomware", "DDoS"], 2, replace=False)
        }
    elif graph_type == "anomaly_detection":
        return {
            "anomaly_count": np.random.randint(3, 8),
            "max_anomaly_day": np.random.randint(1, 100),
            "max_anomaly_value": np.random.randint(80, 120)
        }
    elif graph_type == "severity_vs_mitigation":
        return {
            "high_severity_count": np.random.randint(10, 20),
            "avg_high_severity_time": np.random.uniform(3, 7)
        }
    elif graph_type == "word_cloud":
        return {
            "most_frequent_word": np.random.choice(["Ransomware", "Phishing", "Malware"]),
            "max_word_freq": np.random.randint(50, 100)
        }
    return {}

def graph_labels_to_types(graph_labels):
    graph_types = {
        "Incident Trend": "incident_trend",
        "Impact Heatmap": "impact_heatmap",
        "Severity Timeline": "severity_timeline",
        "Correlation Matrix": "correlation_matrix",
        "Anomaly Detection": "anomaly_detection",
        "Severity vs Mitigation": "severity_vs_mitigation",
        "Word Cloud": "word_cloud"
    }
    return [graph_types[label] for label in graph_labels]

def generate_pdf_report(graph_labels):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    story = []
    styles = getSampleStyleSheet()

    # Title
    story.append(Paragraph("Cybersecurity Analytics Dashboard Report", styles['Title']))
    story.append(Spacer(1, 12))

    # Generate and add content for each graph
    graph_types = graph_labels_to_types(graph_labels)
    
    for graph_type in graph_types:
        # Generate graph image
        fig = create_graph(graph_type)
        img_buffer = BytesIO()
        fig.savefig(img_buffer, format='png')
        img_buffer.seek(0)
        
        # Add graph image to the PDF
        img = Image(img_buffer, width=450, height=300)
        story.append(img)
        story.append(Spacer(1, 12))
        
        # Generate description
        mock_data = generate_mock_data(graph_type)
        description = generate_description(graph_type, mock_data)
        story.append(Paragraph(description, styles['BodyText']))
        story.append(Spacer(1, 24))

    # Build the PDF
    doc.build(story)
    buffer.seek(0)
    
    # Offer the PDF for download
    st.download_button(
        label="Download PDF Report",
        data=buffer,
        file_name="cybersecurity_analytics_report.pdf",
        mime="application/pdf"
    )


col1 , col2 = st.columns(2)

with col1:
    ## Dropdown for selecting the type of report
    report_type = st.selectbox("Select the type of report", ["PDF", "Word", "Excel"])

    if report_type != "PDF":
        st.info("We only support PDF report generation for now.")


with col2:
    col3, col4 = st.columns(2)

    with col3:
        ## Select Time Period
        start_date = st.date_input("Start Date")

    with col4:
        ## Select Time Period
        end_date = st.date_input("End Date")

#graph_types = ["incident_trend", "impact_heatmap", "severity_timeline", "correlation_matrix", "anomaly_detection", "severity_vs_mitigation", "word_cloud"]

graph_labels = st.multiselect("Select the graphs to include in the report", ["Incident Trend", "Impact Heatmap", "Severity Timeline", "Correlation Matrix", "Anomaly Detection", "Severity vs Mitigation", "Word Cloud"])
if st.button("Generate Report", disabled=True if report_type != "PDF" else False):
    ## Generate the report
    generate_pdf_report(graph_labels)
    st.success("Report Generated Successfully")

    