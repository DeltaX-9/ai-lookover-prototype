import streamlit as st
import plotly.graph_objs as go
import plotly.express as px
import pandas as pd
import numpy as np
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import io
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO

# Color scheme
colors = {
    'Ransomware': '#FF4B4B',
    'Phishing': '#FFA600',
    'Vulnerability': '#2EC27E',
    'Other1': '#5465FF',
    'Other2': '#FF6B6B'
}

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

def analysis2(analysis_overview_data):
    st.title("Cybersecurity Analytics Dashboard")


    with st.container(border=True):
        incident_category = st.selectbox(
            "Select an incident category to view its trend",
            ["Ransomware", "Phishing", "Vulnerability"],
            key="incident_category_selectbox_unique"  # Updated key to be unique
        )

        dates = pd.date_range(start='2024-01-01', end=pd.Timestamp.today(), freq='D')
        if incident_category == "Ransomware":
            incidents = np.random.randint(0, 10, size=len(dates))
        elif incident_category == "Phishing":
            incidents = np.random.randint(5, 20, size=len(dates))
        else:  # Vulnerability
            incidents = np.random.randint(2, 15, size=len(dates))

        df = pd.DataFrame({'Date': dates, 'Incidents': incidents})

        st.subheader(f"{incident_category} Incidents Over Time")
        fig = px.line(df, x='Date', y='Incidents', title=f"{incident_category} Incidents Trend")
        fig.update_traces(line_color=colors[incident_category])
        fig.update_layout(height=400, title={'text': f"{incident_category} Incidents Trend", 'y':0.9, 'x':0.5, 'xanchor': 'center', 'yanchor': 'top'})
        fig.add_annotation(text=f"Graph Type: {incident_category}", xref="paper", yref="paper", x=0.98, y=1.05, showarrow=False, font=dict(size=12, color=colors[incident_category]), align="right")
        st.plotly_chart(fig, use_container_width=True)

    col1 , col2 = st.columns([1,1])

    with col1:
        with st.container(border=True):
            # Sector-Based Impact Heatmap
            st.subheader("Sector-Based Impact Heatmap")
            sectors = ['Finance', 'Healthcare', 'Government', 'Education', 'Energy']
            attack_types = ['Malware', 'Phishing', 'DDoS', 'Data Breach', 'Ransomware']
            impact_data = np.random.randint(1, 10, size=(len(sectors), len(attack_types)))
            
            fig = go.Figure(data=go.Heatmap(z=impact_data, x=attack_types, y=sectors, colorscale='YlOrRd'))
            fig.update_layout(title='Sector-Based Impact Heatmap', height=400)
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        with st.container(border=True):
             # Attack Correlation Matrix
            st.subheader("Attack Correlation Matrix")
            correlation_data = np.random.rand(5, 5)
            np.fill_diagonal(correlation_data, 1)
            
            fig = px.imshow(correlation_data, x=attack_types, y=attack_types)
            fig.update_layout(title='Attack Correlation Matrix', height=400)
            st.plotly_chart(fig, use_container_width=True)


    col1 , col2 = st.columns([2,1])

    with col1:
        with st.container(border=True):
            # Incident Severity Timeline
            st.subheader("Incident Severity Timeline")
            dates = pd.date_range(start='2024-01-01',  end=pd.Timestamp.today(), freq='D')
            severity_data = {
                'High': np.random.randint(0, 5, size=len(dates)),
                'Medium': np.random.randint(0, 10, size=len(dates)),
                'Low': np.random.randint(0, 15, size=len(dates))
            }
            df_severity = pd.DataFrame(severity_data, index=dates)
            
            fig = go.Figure()
            for severity, color in zip(severity_data.keys(), colors.values()):
                fig.add_trace(go.Bar(x=dates, y=df_severity[severity], name=severity, marker_color=color))
            fig.update_layout(barmode='stack', title='Incident Severity Timeline', height=400)
            st.plotly_chart(fig, use_container_width=True)

        with st.container(border=True):
            # Anomaly Detection in Incident Volume
            st.subheader("Anomaly Detection in Incident Volume")
            incident_volume = np.random.normal(50, 10, 100)
            anomalies = np.random.choice([0, 1], size=100, p=[0.9, 0.1])
            incident_volume[anomalies == 1] += np.random.randint(30, 50, sum(anomalies))
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=list(range(100)), y=incident_volume, mode='lines', name='Incident Volume', line_color=colors['Other1']))
            fig.add_trace(go.Scatter(x=list(range(100)), y=incident_volume, mode='markers', 
                                    marker=dict(size=8, color=anomalies, colorscale=[[0, colors['Other1']], [1, colors['Ransomware']]]),
                                    name='Anomalies'))
            fig.update_layout(title='Anomaly Detection in Incident Volume', height=400)
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        with st.container(border=True):
            # Incident Word Cloud
            st.subheader("Incident Word Cloud")
            words = ['Malware', 'Phishing', 'DDoS', 'Ransomware', 'Breach', 'Vulnerability', 'Exploit', 'Trojan', 'Botnet', 'Spyware']
            word_freq = {word: np.random.randint(10, 100) for word in words}
            
            wordcloud = WordCloud(width=800, height=400, background_color='white', colormap='viridis').generate_from_frequencies(word_freq)
            
            plt.figure(figsize=(10, 5))
            plt.imshow(wordcloud, interpolation='bilinear')
            plt.axis('off')
            plt.title('Incident Word Cloud')
            buf = io.BytesIO()
            plt.savefig(buf, format='png')
            buf.seek(0)
            st.image(buf)

        with st.container(border=True):

            # Incident Severity vs Time to Mitigation
            st.subheader("Incident Severity vs Time to Mitigation")
            severity = np.random.randint(1, 6, 50)
            time_to_mitigation = np.random.randint(1, 31, 50)
            incident_count = np.random.randint(1, 20, 50)
            
            fig = px.scatter(x=severity, y=time_to_mitigation, size=incident_count, 
                            color=severity, color_continuous_scale=list(colors.values()),
                            labels={'x': 'Severity', 'y': 'Time to Mitigation (days)'})
            fig.update_layout(title='Incident Severity vs Time to Mitigation', height=400)
            st.plotly_chart(fig, use_container_width=True)


    # Add a button to generate PDF report
    if st.button("Generate PDF Report"):
        generate_pdf_report()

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

def generate_pdf_report():
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    story = []
    styles = getSampleStyleSheet()

    # Title
    story.append(Paragraph("Cybersecurity Analytics Dashboard Report", styles['Title']))
    story.append(Spacer(1, 12))

    # Generate and add content for each graph
    graph_types = ["incident_trend", "impact_heatmap", "severity_timeline", "correlation_matrix", "anomaly_detection", "severity_vs_mitigation", "word_cloud"]
    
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
