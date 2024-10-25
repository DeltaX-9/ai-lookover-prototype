import streamlit as st
from routes.component.google_analytics import run_google_analytics
from streamlit_theme import st_theme
from routes.component.news_card import render_news_card
from routes.component.header import render_header
from api.backend import news_feed_index_search_api, get_last_scrap_time
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
import pytz

# Page configuration
st.set_page_config(
    page_title="Cyber Incident News Feed | Digital Fortress",
    page_icon="🏂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Run Google Analytics
run_google_analytics()

# Custom CSS for toast notifications
st.markdown(
    """
    <style>
    [data-testid="stToast"] {
        color: white;
        border-radius: 10px;
        padding: 10px;
        font-size: 1.2em;
        border: 1px solid white;
    }
    /* Style the toast content */
    [data-testid="stToast"] > div {
        color: white;
    }
    /* Style the toast close button */
    [data-testid="stToast"] button[kind="header"] {
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Theme setup
current_theme_base = st_theme()
current_theme = current_theme_base["base"] if current_theme_base else "light"
st.session_state.current_theme = current_theme

# Initialize session state variables
if 'current_page' not in st.session_state:
    st.session_state.current_page = 1
if 'search_query' not in st.session_state:
    st.session_state.search_query = ""
if 'news_data' not in st.session_state:
    st.session_state.news_data = None
if 'last_search_params' not in st.session_state:
    st.session_state.last_search_params = None
if 'only_india' not in st.session_state:
    st.session_state.only_india = False

ITEMS_PER_PAGE = 5

def fetch_news_data(search_query, page, only_india=False):
    """Fetch news data only if search parameters have changed"""
    current_params = {
        "query": search_query,
        "page": page,
        "only_india": only_india
    }
    
    # Only fetch if parameters have changed or no data exists
    if (st.session_state.last_search_params != current_params or 
        st.session_state.news_data is None):
        
        params = {
            "query": "" if search_query == "" else search_query,
            "size": ITEMS_PER_PAGE,
            "skip": (page - 1) * ITEMS_PER_PAGE,
        }
        
        st.session_state.news_data = news_feed_index_search_api(params, only_india)
        st.session_state.last_search_params = current_params
    
    return st.session_state.news_data

def format_timestamp(timestamp_str):
    """Format UTC timestamp to IST with proper suffixes"""
    utc_time = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
    ist_tz = pytz.timezone('Asia/Kolkata')
    ist_time = utc_time.astimezone(ist_tz)
    
    formatted_time = ist_time.strftime("%B %d, %Y, %I:%M:%S %p").replace(' 0', ' ')
    day = ist_time.day
    suffix = "th" if 4 <= day <= 20 or 24 <= day <= 30 else {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
    return formatted_time.replace(f" {day},", f" {day}{suffix},")

def handle_india_toggle():
    """Handle state changes when India toggle is switched"""
    st.session_state.news_data = None  # Force data refresh
    st.session_state.current_page = 1  # Reset to first page
    # Remove st.rerun() from here

# Render header and title
render_header("News Feed")
st.title("Cyber Incident News Feed 📰")
st.write("\n\n")

# Create two-column layout
col1, col2 = st.columns([2, 1])

marquee_data = [
    {
      "title": "Cisco fixed tens of vulnerabilities, including an actively exploited one",
      "url": "https://securityaffairs.com/170203/breaking-news/cisco-fixed-tens-of-vulnerabilities-including-actively-exploited-one.html"
    },
    {
      "title": "FortiJump flaw CVE-2024-47575 has been exploited in zero-day attacks since June 2024",
      "url": "https://securityaffairs.com/170189/hacking/fortijump-flaw-exploited-since-june-2024.html"
    },
    {
      "title": "U.S. CISA adds Fortinet FortiManager flaw to its Known Exploited Vulnerabilities catalog",
      "url": "https://securityaffairs.com/170175/hacking/us-cisa-adds-fortinet-fortimanager-flaw-known-exploited-vulnerabilities-catalog.html"
    },
    {
      "title": "Digital Echo Chambers and Erosion of Trust - Key Threats to the US Elections",
      "url": "https://securityaffairs.com/170164/security/key-threats-to-the-us-elections.html"
    },
    {
      "title": "Crooks are targeting Docker API servers to deploy SRBMiner",
      "url": "https://securityaffairs.com/170144/malware/docker-remote-api-servers-srbminer.html"
    },
    {
      "title": "Why DSPM is Essential for Achieving Data Privacy in 2024",
      "url": "https://securityaffairs.com/170137/security/dspm-data-privacy-2024.html"
    },
    {
      "title": "SEC fined 4 companies for misleading disclosures about the impact of the SolarWinds attack",
      "url": "https://securityaffairs.com/170125/laws-and-regulations/sec-fined-4-companies-misleading-disclosures-impact-solarwinds-attack.html"
    },
    {
      "title": "Samsung zero-day flaw actively exploited in the wild",
      "url": "https://securityaffairs.com/170119/security/samsung-zero-day-activey-exploited.html"
    },
    {
      "title": "Experts warn of a new wave of Bumblebee malware attacks",
      "url": "https://securityaffairs.com/170112/malware/bumblebee-malware-attacks.html"
    },
    {
      "title": "U.S. CISA adds ScienceLogic SL1 flaw to its Known Exploited Vulnerabilities catalog",
      "url": "https://securityaffairs.com/170104/security/u-s-cisa-adds-sciencelogic-sl1-flaw-to-its-known-exploited-vulnerabilities-catalog.html"
    },
    {
      "title": "VMware failed to fully address vCenter Server RCE flaw CVE-2024-38812",
      "url": "https://securityaffairs.com/170096/security/vmware-failed-to-fix-rce-vcenter-server-cve-2024-38812.html"
    },
    {
      "title": "Cisco states that data published on cybercrime forum was taken from public-facing DevHub environment",
      "url": "https://securityaffairs.com/170075/cyber-crime/cisco-confirms-a-security-breach.html"
    },
    {
      "title": "Internet Archive was breached twice in a month",
      "url": "https://securityaffairs.com/170068/data-breach/internet-archive-second-data-breach.html"
    },
    {
      "title": "Unknown threat actors exploit Roundcube Webmail flaw in phishing campaign",
      "url": "https://securityaffairs.com/170055/hacking/roundcube-flaw-exploited-in-phishing-attack.html"
    },
    {
      "title": "SECURITY AFFAIRS MALWARE NEWSLETTER – ROUND 16",
      "url": "https://securityaffairs.com/170047/malware/security-affairs-malware-newsletter-round-16.html"
    },
    {
      "title": "Security Affairs newsletter Round 494 by Pierluigi Paganini – INTERNATIONAL EDITION",
      "url": "https://securityaffairs.com/170041/breaking-news/security-affairs-newsletter-round-494-by-pierluigi-paganini-international-edition.html"
    },
    {
      "title": "F5 fixed a high-severity elevation of privilege vulnerability in BIG-IP",
      "url": "https://securityaffairs.com/170022/security/f5-patches-big-ip-elevation-of-privilege-bug.html"
    },
    {
      "title": "U.S. CISA adds Veeam Backup and Replication flaw to its Known Exploited Vulnerabilities catalog",
      "url": "https://securityaffairs.com/170014/security/u-s-cisa-adds-veeam-backup-and-replication-flaw-to-its-known-exploited-vulnerabilities-catalog.html"
    },
    {
      "title": "North Korea-linked APT37 exploited IE zero-day in a recent attack",
      "url": "https://securityaffairs.com/169983/apt/north-korea-apt37-ie-zero-day.html"
    },
    {
      "title": "Omni Family Health data breach impacts 468,344 individuals",
      "url": "https://securityaffairs.com/169972/data-breach/omni-family-health-disclosed-a-data-breach.html"
    },
    {
      "title": "Iran-linked actors target critical infrastructure organizations",
      "url": "https://securityaffairs.com/169960/apt/iran-linked-actors-a-year-long-campaign.html"
    },
    {
      "title": "macOS HM Surf flaw in TCC allows bypass Safari privacy settings",
      "url": "https://securityaffairs.com/169945/security/macos-hm-surf-flaw-tcc-bypass-safari-privacy-settings.html"
    },
    {
      "title": "Two Sudanese nationals indicted for operating the Anonymous Sudan group",
      "url": "https://securityaffairs.com/169937/hacktivism/anonymous-sudan-members-arrested.html"
    },
    {
      "title": "Russia-linked RomCom group targeted Ukrainian government agencies since late 2023",
      "url": "https://securityaffairs.com/169928/apt/romcom-targeted-ukrainian-government-agencies.html"
    },
    {
      "title": "A critical flaw in Kubernetes Image Builder could allow attackers to gain root access",
      "url": "https://securityaffairs.com/169919/security/kubernetes-image-builder-critical-flaw.html"
    },
    {
      "title": "VMware fixes high-severity SQL injection flaw CVE-2024-38814 in HCX",
      "url": "https://securityaffairs.com/169904/security/vmware-sql-injection-flaw-cve-2024-38814.html"
    },
    {
      "title": "Brazil's Polícia Federal arrested the notorious hacker USDoD",
      "url": "https://securityaffairs.com/169914/cyber-crime/brazils-policia-federal-arrested-hacker-usdod.html"
    },
    {
      "title": "Finnish Customs dismantled the dark web drugs market Sipulitie",
      "url": "https://securityaffairs.com/169893/cyber-crime/finnish-customs-dismantled-sipulitie.html"
    },
    {
      "title": "U.S. CISA adds Microsoft Windows Kernel, Mozilla Firefox and SolarWinds Web Help Desk bugs to its Known Exploited Vulnerabilities catalog",
      "url": "https://securityaffairs.com/169882/hacking/u-s-cisa-microsoft-windows-kernel-mozilla-firefox-solarwinds-web-help-desk-bugs-known-exploited-vulnerabilities-catalog.html"
    },
    {
      "title": "GitHub addressed a critical vulnerability in Enterprise Server",
      "url": "https://securityaffairs.com/169873/security/github-addressed-ctitical-flaw-in-enterprise-server.html"
    },
    {
      "title": "A new Linux variant of FASTCash malware targets financial systems",
      "url": "https://securityaffairs.com/169860/malware/new-linux-variant-fastcash-malware-targets-financial-systems.html"
    },
    {
      "title": "WordPress Jetpack plugin critical flaw impacts 27 million sites",
      "url": "https://securityaffairs.com/169848/uncategorized/wordpress-jetpack-plugin-critical-flaw.html"
    },
    {
      "title": "Pokemon dev Game Freak discloses data breach",
      "url": "https://securityaffairs.com/169817/data-breach/game-freak-data-breach.html"
    },
    {
      "title": "U.S. CISA adds Fortinet products and Ivanti CSA bugs to its Known Exploited Vulnerabilities catalog",
      "url": "https://securityaffairs.com/169804/security/u-s-cisa-adds-fortinet-products-and-ivanti-csa-bugs-known-exploited-vulnerabilities-catalog.html"
    },
    {
      "title": "Nation-state actor exploited three Ivanti CSA zero-days",
      "url": "https://securityaffairs.com/169778/apt/ivanti-cloud-service-appliance-three-zero.html"
    },
    {
      "title": "Dutch police dismantled dual dark web market 'Bohemia/Cannabia'",
      "url": "https://securityaffairs.com/169743/cyber-crime/dutch-police-dismantled-dark-web-market-bohemia-cannabia.html"
    }
]

with col1:

    st.markdown("**Latest Cyber-Security News and Incidents. Visit [Real-Time Search Engine](/search) for more.**")

  # Create news links with styled separators
    news_links = ' &nbsp;&nbsp;|&nbsp;&nbsp; '.join([
        f'<a href="{item["url"]}" target="_blank" class="news-link">{item["title"]}</a>' 
        for item in marquee_data
    ])

    # Create the marquee with the news links and CSS
    marquee_text = f"""
    <style>
        .news-link {{
            color: white;
            text-decoration: none;
            transition: text-decoration 0.3s ease;
        }}
        .news-link:hover {{
            text-decoration: underline;
        }}
    </style>
    <div style="padding: 6px; border-radius: 5px; border: 1px solid white;">
        <marquee behavior="scroll" direction="left" scrollamount="5" style="color: white; font-weight: bold;">
            {news_links}
        </marquee>
    </div>
    """

    col3, col4 = st.columns([3, 2])
    
    # News feed header and last scrap time

    with col3:
        last_scrap_time = get_last_scrap_time()
        formatted_time = format_timestamp(last_scrap_time['timestamp'])

        # Add toggle with on_change callback
        only_india_on = st.toggle(
            "**Show only India Cyber News**‏‏‎ ‎‏‏‎ ‎🇮🇳",
            value=st.session_state.only_india,
            on_change=handle_india_toggle,
            key="india_toggle"
        )
        st.markdown(f"Last updated at: **{formatted_time}**")


        # Update session state and trigger rerun after the toggle
        if only_india_on != st.session_state.only_india:
            st.session_state.only_india = only_india_on
            st.rerun()

        if only_india_on:
            st.toast("Only India News is shown", icon="🇮🇳")

    # Search functionality
    with col4:
        search_query = st.text_input(
            "Search",
            placeholder="Search anything..."
        )

        if search_query:
            st.toast(f"Searching for: {search_query}", icon="🔍")
        
        # Update session state if search query changes
        if search_query != st.session_state.search_query:
            st.session_state.search_query = search_query
            st.session_state.current_page = 1  # Reset to first page
            st.session_state.news_data = None  # Force refresh of data

    st.markdown(marquee_text, unsafe_allow_html=True)

    st.write("\n\n")
    # Fetch and display news items
    with st.spinner("Fetching news items..."):
        news_data = fetch_news_data(
            st.session_state.search_query,
            st.session_state.current_page,
            only_india_on
        )
        news_items = news_data["data"]

    # Progress bar for visual feedback
    progress_bar = st.progress(0, text="Filtering news items...")
    progress_bar.empty()

    # Display news items
    for item in news_items:
        st.markdown(
            render_news_card(
                item["content"]["title"],
                item["content"]["summary"],
                item["created_at"],
                item["metadata"]["author"],
                item["source"]["url"],
                threat_info=item["threat_info"],
                tags=item["content"]["keywords"],
                item_id=str(item["id"]),
            ),
            unsafe_allow_html=True
        )

    # Pagination controls
    col_prev, col_spacer, col_next = st.columns([1, 10, 1])

    def handle_page_change():
        st.session_state.news_data = None  # Force refresh when page changes

    with col_prev:
        if st.button("← Prev", disabled=st.session_state.current_page == 1, key="prev_button"):
            st.session_state.current_page -= 1
            handle_page_change()
            st.rerun()

    with col_next:
        if st.button("Next →", key="next_button"):
            st.session_state.current_page += 1
            handle_page_change()
            st.rerun()

    # Custom CSS for pagination buttons
    st.markdown("""
    <style>
        div[data-testid="column"]:nth-of-type(1) button {
            width: 100%;
            margin-right: 0;
            box-sizing: border-box;
        }
        div[data-testid="column"]:nth-of-type(3) button {
            width: 100%;
            margin-left: 0;
            box-sizing: border-box;
        }
        div[data-testid="column"]:nth-of-type(2) {
            text-align: center;
        }
    </style>
    """, unsafe_allow_html=True)

# Analysis Column
with col2:
    # Trending Attack Words
    with st.container(border=True):
        data = {
            'trending_attack_words': [
                'Ransomware Attack', 'Phishing Attack', 'Data Leak', 'DDoS Attack', 
                'Credential Stuffing', 'Malware Infection', 'Zero-day Exploit', 
                'Insider Threat', 'SQL Injection', 'Advanced Persistent Threat (APT)'
            ],
            'percentage': [45, 30, 28, 25, 18, 15, 12, 10, 8, 5],
            'impact_rate': ['High', 'Medium', 'High', 'Medium', 'Low', 'High', 
                          'Critical', 'Medium', 'Low', 'Critical'],
            'detection_rate': [75, 80, 70, 65, 55, 85, 40, 50, 60, 35],
        }

        data_df = pd.DataFrame(data)

        st.subheader("Trending Attack Words")
        st.info(
            body="Here are the trending attack words and their impact rates.",
        )
        st.dataframe(
            data_df,
            column_order=("trending_attack_words", "percentage", "impact_rate"),
            hide_index=True,
            width=None,
            column_config={
                "trending_attack_words": st.column_config.TextColumn(
                    "Trending Attack Words",
                ),
                "percentage": st.column_config.ProgressColumn(
                    "Attack Percentage",
                    format="%f%%",
                    min_value=0,
                    max_value=100,
                ),
                "impact_rate": st.column_config.SelectboxColumn(
                    "Impact Rate",
                    options=["Low", "Medium", "High", "Critical"],
                ),
            }, 
            use_container_width=True
        )

    # Top Threat Sources
    with st.container(border=True):
        st.subheader("Top Threat Sources")

        # Pie chart data
        labels = ['Other Web Sources', 'Twitter', 'RSS Feed', 'Reddit RSS', 'Dark Web']
        values = [450, 300, 150, 100, 50]

        # Create pie chart
        fig = go.Figure(
            go.Pie(
                labels=labels,
                values=values,
                hole=0.3,
                marker=dict(
                    colors=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99', '#c2c2f0'],
                    line=dict(color='#000000', width=2)
                ),
                hoverinfo="label+percent",
                textinfo="label+value",
                pull=[0.1, 0, 0, 0, 0],
            )
        )

        # Customize pie chart layout
        fig.update_layout(
            paper_bgcolor='#000000',
            plot_bgcolor='#000000',
            margin=dict(t=4, b=4, l=4, r=4),
            showlegend=True
        )

        # Display pie chart
        st.plotly_chart(fig, use_container_width=True)