import streamlit as st
st.set_page_config(page_title="SIH 2024 | About Us", page_icon="🔍", layout="wide", initial_sidebar_state="collapsed" )

from routes.component.header import render_header
from routes.component.google_analytics import run_google_analytics

## run_google_analytics() 
def centered_card(event):
    # Custom CSS for centering and styling
    st.markdown("""
    <style>
    .centered-card {
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100%;
        padding: 20px;
    }
    .card-content {
        background-color: black;
        border-radius: 10px;
        padding: 80px 20px 50px 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        text-align: center;
        max-width: 400px;
        width: 100%;
        border: 1px solid #e6e6e6;
    }
    .card-title {
        font-size: 28px;
        font-weight: bold;
        margin-bottom: 10px;
        color: white;
    }
    .card-text {
        color: #e6e6e6;
        margin-bottom: 15px;
        font-weight: bold;
        
    }
    .card-image {
        width: 175px;
        height: 175px;
        border-radius: 50%;
        object-fit: cover;
        margin-bottom: 20px;
    }
    .card-links {
        display: flex;
        justify-content: center;
        gap: 20px;
        text-decoration: underline;
        text-decoration-color: #4da6ff;

    }
    .card-link {
        color: #4da6ff;
        text-decoration: none;
    }
    .card-link:hover {
        text-decoration: underline;
    }
    .download-button {
        margin-top: 20px;
        background-color: #000;
        color: white;
        padding: 10px 20px;
        border-radius: 5px;
        text-decoration: none;
        transition: background-color 0.3s ease;
        border: 1px solid #e6e6e6;
        cursor: text;
        user-select: text;
        -webkit-user-select: text; /* Safari */
        -moz-user-select: text; /* Firefox */
        -ms-user-select: text; /* IE/Edge */
    }
    .download-button:hover {
        background-color: #f5f5f5;
        color: black;
    }

    </style>
                
    <script>
    function downloadResume(url) {
        window.open(url, '_blank');
    }
    </script>

    """, unsafe_allow_html=True)

    # Card HTML
    st.markdown(f"""
        <div class="centered-card">
            <div class="card-content">
                <img src="{event["image_url"]}" alt="Profile Picture" class="card-image">
                <div class="card-title">{event["name"]}</div>
                    <p class="card-text">{event["role"]}</p>
                    <div class="card-links">
                        <a href="{event["linkedin_link"]}" target="_blank" class="card-link">LinkedIn</a>
                        <a href="{event["github_link"]}" target="_blank" class="card-link">Github</a>
                    </div>
            <button select href="mailto:{event["email_id"]}" class="download-button">{event["email_id"]}</button>            
            </div>
        </div>
    """, unsafe_allow_html=True)

    
data = [
    {
        "name": "Rishit Lunia",
        "role": "Data Scientist & Analyst",
        "linkedin_link": "https://www.linkedin.com/in/rishit-lunia-b3a33b226",
        "github_link": "https://github.com/RishitLunia3108",
        "resume_link": "https://www.google.com",
        "email_id": "rishitlunia123@gmail.com",
        "image_url": "https://i.ibb.co/stLXd9B/310004707-1221512108392705-1311195048092329231-n.jpg"
    },
    {
        "name": "Apeksha Shah",
        "role": "Data Scientist & Analyst",
        "linkedin_link": "https://in.linkedin.com/in/apeksha-shah-5a560525b",
        "github_link": "https://github.com/ShahApeksha",
        "resume_link": "https://www.google.com",
        "email_id": "apeksha.shah3195@gmail.com",
        "image_url" : "https://media.licdn.com/dms/image/v2/D4D03AQFpSAR-v6ai_w/profile-displayphoto-shrink_200_200/profile-displayphoto-shrink_200_200/0/1719604930948?e=2147483647&v=beta&t=SFmBnD09LsdebXEW_BBmX9DyyQx8zAUHbgtfCAUP9CA"
    },
    {
        "name": "Rashi Batra",
        "role": "Developer",
        "linkedin_link": "https://in.linkedin.com/in/rashi-batra-4170602a7",
        "github_link": "https://github.com/rashibatra19",
        "resume_link": "https://www.google.com",
        "email_id": "rashibatra78@gmail.com",
        "image_url" :"https://media.licdn.com/dms/image/v2/D4D03AQEjVvfXh6OP-Q/profile-displayphoto-shrink_200_200/profile-displayphoto-shrink_200_200/0/1712516783496?e=2147483647&v=beta&t=zx91MShMviLPvHb0RN_gu2Id-XWjB_MubtAuiCOnbQc"
    },
    {
        "name": "Dev Sapariya",
        "role": "Developer",
        "linkedin_link": "https://in.linkedin.com/in/devsapariya94",
        "github_link": "https://github.com/devsapariya94",
        "resume_link": "https://www.google.com",
        "email_id": "devsapariya94@gmail.com",
        "image_url": "https://i.ibb.co/72SvHGH/394306038-353631503897842-6728638528249344821-n.jpg"
    },
    {
        "name": "Dhvani Chokshi",
        "role": "Developer",
        "linkedin_link": "https://in.linkedin.com/in/dhvanichokshi19",
        "github_link": "https://github.com/DhvaniChokshi19",
        "resume_link": "https://www.google.com",
        "email_id": "dhvani.cce21@sot.pdpu.ac.in",
        "image_url": "https://i.ibb.co/5rf11Gy/Untitled.jpg"
    },
    {
        "name": "Abhisht Chouhan",
        "role": "Team Lead | Developer",
        "linkedin_link": "https://www.linkedin.com/in/imabhisht",
        "github_link": "https://www.github.com/imabhisht",
        "resume_link": "https://www.google.com",
        "email_id": "abhishtchouhan@gmail.com",
        "image_url": "https://media.licdn.com/dms/image/D4D03AQEKRv4BqrmClA/profile-displayphoto-shrink_400_400/0/1705257576496?e=2147483647&v=beta&t=caFVt31RgI8BL3_5z_M-8MdwqaxVwXpbbcjAZB3Tnqg"
    }
]


st.title("About Us | Smart India Hackathon 2024 🇮🇳")
st.write("This project was developed during the Smart India Hackathon 2024 (SIH 2024), addressing Problem Statement ID 1677 from NTRO (National Technical Research Organization). The goal was to create a tool that provides real-time feeds of cyber incidents related to Indian cyberspace, enhancing national cybersecurity awareness and response.")
st.info("In case of any queries or feedback, feel free to reach out to us at Email or LinkedIn.", icon="ℹ️")
st.markdown("---")
col1 , col2, col3 = st.columns(3)

with col1:
    centered_card(data[0])
    centered_card(data[3])



with col2:
    centered_card(data[1])
    centered_card(data[4])


with col3:
    centered_card(data[2])
    centered_card(data[5])
