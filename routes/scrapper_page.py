# import streamlit as st
# from pathlib import Path
# # Set layout to wide
# st.set_page_config(layout="wide")

# # Title and description
# st.title("Scrapper Sources")
# st.write("This page allows you to enable the scrapper to scrape data from the web. After enabling the scrapper, you can customize the scrapper to scrape data from a specific website.")

# # Create a row of 4 columns
# row1 = st.columns(4)

# sources = ["Twitter (X)", "Instagram",""]

# columns = st.columns(2)

# with columns[0]:
#     tile = columns[0].container(border=True)
#     tile.header("Sources")

#     source = tile.selectbox("Select Source", sources)
    
#     tile.divider()

#     tile.header("Schedule Scrapper") 




# with columns[1]:
#     tile = columns[1].container(border=True)
#     tile.header("Customize Scrapper")
#     expander = tile.expander("See explanation")
#     expander.tabs(["How to customize scrapper", "How to enable scrapper"])
import streamlit as st
from pathlib import Path

# Set layout to wide
st.set_page_config(layout="wide")

def scrapper_page():
    # Title and description
    st.title("Scrapper Sources")
    st.write("This page allows you to enable the scrapper to scrape data from the web. After enabling the scrapper, you can customize the scrapper to scrape data from a specific website.")

    # Create columns
    columns = st.columns(2)

    with columns[0]:
        st.header("Sources")
        sources = ["Twitter (X)", "Instagram", "Other"]
        source = st.selectbox("Select Source", sources)
        st.write(f"You selected: {source}")
    
    with columns[1]:
        if source == "Twitter (X)":
            st.header("Schedule Scrapper")
            st.write("You can schedule the scrapper to scrape data from Twitter.")
            st.write("You can customize the scrapper to scrape data from a specific website.")
            
            st.header("Customize Scrapper")
            st.write("Customize the scrapper parameters:")
            
            custom_map_function = st.text_area("Custom Map Function", value="(object) => { return {...object} }")
            include_search_terms = st.checkbox("Include Search Terms")
            max_items = st.number_input("Max Items", value=1000)
            minimum_favorites = st.number_input("Minimum Favorites", value=5)
            minimum_replies = st.number_input("Minimum Replies", value=5)
            minimum_retweets = st.number_input("Minimum Retweets", value=5)
            only_image = st.checkbox("Only Image")
            only_quote = st.checkbox("Only Quote")
            only_twitter_blue = st.checkbox("Only Twitter Blue")
            only_verified_users = st.checkbox("Only Verified Users")
            only_video = st.checkbox("Only Video")
            search_terms = [
                "threat intelligence",
                "credit card",
                "phishing",
                "hack",
                "threat",
                "cyber news",
                "attack",
                "data leak",
                "ransomware",
                "DDoS",
                "malware",
                "spyware",
                "APT (Advanced Persistent Threat)",
                "vulnerability",
                "data breach",
                "cybersecurity",
                "identity theft",
                "zero-day",
                "dark web",
                "encryption",
                "cyber attack",
                "brute force attack",
                "credential stuffing",
                "social engineering",
                "exploit",
                "botnet",
                "insider threat",
                "SQL injection",
                "cyber crime",
                "data privacy",
                "CVE (Common Vulnerabilities and Exposures)",
                "penetration testing",
                "security incident",
                "password breach",
                "two-factor authentication",
                "cyber espionage",
                "supply chain attack",
                "vishing",
                "keylogger",
                "unauthorized access",
                "exfiltration",
                "cyber threat actor",
                "cyber warfare",
                "digital forensics",
                "cyber defense",
                "denial of service",
                "whaling",
                "spear phishing",
                "cybercriminals",
                "TTPs (Tactics, Techniques, and Procedures)",
                "MITRE ATT&CK",
                "OSINT (Open Source Intelligence)",
                "malicious payload",
                "rootkit",
                "watering hole attack",
                "drive-by download",
                "ransomware as a service",
                "BEC (Business Email Compromise)",
                "fake news",
                "deepfake",
                "IoT security",
                "cloud security",
                "firewall evasion",
                "zero trust security",
                "attack surface",
                "cryptojacking",
                "threat actor groups",
                "hacking forum",
                "exploit kit",
                "fileless malware",
                "sandbox evasion",
                "phishing kits",
                "insider fraud",
                "cyber insurance",
                "digital fraud",
                "ransom demand",
                "threat landscape",
                "honeypot",
                "cyber resilience",
                "vulnerability exploitation",
                "man-in-the-middle attack",
                "malvertising",
                "threat detection",
                "cybersecurity incident response",
                "threat hunting",
                "cyber threat sharing",
                "cryptography attacks",
                "mobile malware",
                "critical infrastructure security",
                "nation-state attack",
                "APT group",
                "DNS poisoning",
                "phishing campaign",
                "password spraying",
                "account takeover",
                "deep packet inspection",
                "exploit chain",
                "vulnerability management",
                "cross-site scripting (XSS)",
                "cyber extortion",
                "remote access trojan (RAT)",
                "phishing scam",
                "SCADA security",
                "ICS security (Industrial Control Systems)",
                "command and control (C2)",
                "worm attack",
                "stealth malware",
                "ransomware gang",
                "data exfiltration",
                "SSL/TLS vulnerabilities",
                "buffer overflow",
                "attack vector",
                "code injection",
                "APT campaigns",
                "data theft",
                "pharming",
                "internet of threats",
                "machine learning threats",
                "AI-based attack",
                "quantum cryptography",
                "cyber warfare tactics",
                "supply chain risk",
                "email spoofing"
            ]
            sort = st.selectbox("Sort", ["Latest", "Popular"])
            tweet_language = st.selectbox("Tweet Language", ["en", "es", "fr", "de", "ja", "ko", "pt", "ru", "ar", "hi", "tr"])
            
            st.write("You selected the following search terms:")
            for term in search_terms:
                st.write(f"- {term}")
