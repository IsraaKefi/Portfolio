import streamlit as st
from streamlit_option_menu import option_menu
import plotly.express as px
import pandas as pd

# 1. PAGE CONFIGURATION
st.set_page_config(page_title="Portfolio | Israa KEFI", page_icon="📊", layout="wide")

# 2. FLUID & LUMINOUS DESIGN (Light Mode 2026)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght=300;400;500;600;700&display=swap');
    
    /* White background and dark text */
    html, body, [data-testid="stAppViewContainer"] {
        background-color: #FFFFFF !important;
        color: #1E293B !important;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    /* Dedicated Name Header Styling */
    .name-header {
        font-size: 24px;
        font-weight: 700;
        letter-spacing: -0.02em;
        margin-bottom: 5px;
        background: linear-gradient(135deg, #4F46E5 0%, #0284C7 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    /* Crisp and airy titles */
    .main-title { 
        font-size: 52px; 
        font-weight: 700; 
        letter-spacing: -0.04em; 
        line-height: 1.15;
        margin-bottom: 12px;
        color: #0F172A;
    }
    .highlight { 
        background: linear-gradient(135deg, #0284C7 0%, #4F46E5 100%); 
        -webkit-background-clip: text; 
        -webkit-text-fill-color: transparent; 
    }
    .subtitle { 
        font-size: 22px; 
        color: #64748B; 
        font-weight: 400;
        margin-bottom: 40px; 
    }
    
    /* Smooth Light Cards (Soft and organic shadows) */
    .smooth-card {
        background: #F8FAFC;
        padding: 30px;
        border-radius: 24px;
        border: 1px solid #E2E8F0;
        margin-bottom: 25px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
        transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .smooth-card:hover {
        transform: translateY(-6px);
        background: #FFFFFF;
        border-color: #38BDF8;
        box-shadow: 0 20px 25px -5px rgba(14, 165, 233, 0.1), 0 10px 10px -5px rgba(14, 165, 233, 0.04);
    }
    .smooth-card h3 { 
        color: #0F172A !important; 
        font-size: 24px; 
        font-weight: 600;
        margin-top: 0;
        margin-bottom: 5px;
    }
    .project-date {
        color: #0284C7;
        font-weight: 600;
        font-size: 14px;
        margin-bottom: 15px;
    }
    .smooth-card p {
        color: #475569 !important;
    }
    .project-list {
        margin-top: 15px;
        padding-left: 20px;
        color: #475569;
    }
    .project-list li {
        margin-bottom: 8px;
    }
    
    /* Pill style tags in light mode */
    .pill-tag {
        background: #F1F5F9;
        color: #475569;
        padding: 6px 14px;
        border-radius: 100px;
        font-size: 13px;
        font-weight: 500;
        display: inline-block;
        margin-right: 8px;
        margin-bottom: 10px;
        border: 1px solid #E2E8F0;
        transition: all 0.3s ease;
    }
    .smooth-card:hover .pill-tag {
        background: rgba(14, 165, 233, 0.1);
        color: #0284C7;
        border-color: rgba(14, 165, 233, 0.2);
    }
    
    /* Modern Button */
    .stButton>button {
        background: linear-gradient(135deg, #0EA5E9 0%, #2563EB 100%);
        color: white !important;
        border: none;
        padding: 14px 32px;
        border-radius: 14px;
        font-size: 16px;
        font-weight: 600;
        box-shadow: 0 10px 25px -5px rgba(14, 165, 233, 0.4);
        transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 15px 30px -5px rgba(14, 165, 233, 0.6);
    }
    
    /* Form text inputs */
    input, textarea {
        background-color: #FFFFFF !important;
        color: #1E293B !important;
        border: 1px solid #E2E8F0 !important;
    }
    
    /* Streamlit Cleanup */
    footer, header, [data-testid="stSidebar"] { visibility: hidden; }
    .block-container { padding-top: 3rem !important; padding-bottom: 3rem !important; }
    </style>
""", unsafe_allow_html=True)

# 3. CLEAR & FLUID NAVIGATION BAR
selected = option_menu(
    menu_title=None,
    options=["Home", "About Me", "Projects", "Blog", "Contact"],
    icons=["house", "heart", "folder2-open", "feather", "chat-square-text"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    key="portfolio_main_nav",
    styles={
        "container": {"padding": "6px!important", "background-color": "#F1F5F9", "border-radius": "20px", "border": "1px solid #E2E8F0"},
        "icon": {"color": "#64748B", "font-size": "15px"}, 
        "nav-link": {"color": "#64748B", "font-size": "15px", "text-align": "center", "margin":"0px 5px", "border-radius": "14px", "padding": "10px 0px", "transition": "all 0.3s ease"},
        "nav-link-selected": {"background-color": "#FFFFFF", "color": "#0284C7", "font-weight": "600", "box-shadow": "0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px 0 rgba(0, 0, 0, 0.06)", "border": "1px solid #E2E8F0"},
    }
)

st.markdown("<br><br>", unsafe_allow_html=True)

# 4. SECTION LOGIC

# 🏠 SECTION : HOME
if selected == "Home":
    col1, col2 = st.columns([3, 2], gap="large")
    with col1:
        st.markdown("<div class='name-header'>✨ Israa KEFI</div>", unsafe_allow_html=True)
        st.markdown("<h1 class='main-title'>Make data talk.<br>Drive strategic <span class='highlight'>decisions</span>.</h1>", unsafe_allow_html=True)
        st.markdown("<p class='subtitle'>Junior Data Analyst — Specializing in business insights and SQL architectures.</p>", unsafe_allow_html=True)
        st.write("""
            I filter out the visual and technical noise from complex datasets to uncover clear, actionable narratives. 
            My approach blends mathematical rigor, mastery of the Python/SQL stack, and a keen eye for compelling visual delivery.
        """)
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # --- CV DOWNLOAD BUTTON ---
        try:
            with open("Mon_CV.pdf", "rb") as file:
                pdf_data = file.read()
            st.download_button(
                label="💼 Download my CV (PDF)",
                data=pdf_data,
                file_name="CV_Data_Analyst.pdf",
                mime="application/pdf"
            )
        except FileNotFoundError:
            st.warning("⚠️ File 'Mon_CV.pdf' not found in the project directory.")
            
    with col2:
        try:
            st.markdown("<div style='border-radius: 32px; overflow: hidden; box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1);'>", unsafe_allow_html=True)
            st.image("Profile Picture.png", use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)
        except:
            st.markdown("""
            <div style='border-radius: 32px; overflow: hidden; box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1);'>
                <img src='https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600' style='width:100%; display:block;'>
            </div>
            """, unsafe_allow_html=True)

# 👤 SECTION : ABOUT ME
elif selected == "About Me":
    st.markdown("<h2 style='font-size:32px; font-weight:700; margin-bottom:30px; color:#0F172A;'>My Ecosystem</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3, gap="large")
    with col1:
        st.markdown("""
        <div class='smooth-card'>
            <h3>🐍 Engine</h3>
            <p style='margin-bottom:20px;'>Manipulation and engineering of raw datasets.</p>
            <span class='pill-tag'>Python</span><span class='pill-tag'>SQL (PostgreSQL / MySQL)</span>
            <span class='pill-tag'>Pandas</span><span class='pill-tag'>NumPy</span>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='smooth-card'>
            <h3>🎨 Visuals</h3>
            <p style='margin-bottom:20px;'>Clear reporting and decision-making dashboards.</p>
            <span class='pill-tag'>Power BI</span><span class='pill-tag'>Tableau</span>
            <span class='pill-tag'>Plotly</span><span class='pill-tag'>Streamlit</span>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class='smooth-card'>
            <h3>⚡ Mindset</h3>
            <p style='margin-bottom:20px;'>Soft skills tailored to drive business outcomes.</p>
            <span class='pill-tag'>Data Storytelling</span><span class='pill-tag'>KPI Design</span>
            <span class='pill-tag'>ETL Rigor</span><span class='pill-tag'>Product Mindset</span>
        </div>
        """, unsafe_allow_html=True)

# 📊 SECTION : PROJECTS
elif selected == "Projects":
    st.markdown("<h2 style='font-size:32px; font-weight:700; margin-bottom:10px; color:#0F172A;'>Selected Work</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color:#64748B; margin-bottom:40px;'>Real business cases, clean data, measurable results.</p>", unsafe_allow_html=True)
    
    # 🔥 FLAGSHIP PROJECT: AP-HP
    st.markdown("""
    <div class='smooth-card'>
        <h3>🏥 HR Data Analyst — Apprenticeship</h3>
        <div class='project-date'>Oct. 2025 - Sept. 2026 | AP-HP Headquarters, Paris</div>
        <p>Integrated within the HR Data team (non-medical staff). Fully autonomous in migrating and modernizing the BI ecosystem for tracking Study Allocation Contracts (CAE).</p>
        <ul class='project-list'>
            <li><b>Reverse Engineering & Modeling</b>: Deep analysis of business workflows and complete reverse engineering of a legacy MS Access application.</li>
            <li><b>Data Migration</b>: Designed a robust relational architecture and migrated the entire database to <b>MySQL</b> using <b>DBeaver</b>.</li>
            <li><b>ETL Automation</b>: Replaced historical manual Excel processing with end-to-end automated scripts in <b>Python</b> and advanced staging via <b>Power Query</b>.</li>
            <li><b>Data Viz & DAX</b>: Deployed decision-making dashboards on <b>Power BI</b>, modeling complex performance metrics written in <b>advanced DAX</b>.</li>
            <li><b>Stakeholder Management</b>: Conducted business requirement gathering workshops with HR operations teams and drafted exhaustive functional specifications.</li>
        </ul>
        <br>
        <span class='pill-tag'>MySQL</span><span class='pill-tag'>Python</span><span class='pill-tag'>Power BI</span><span class='pill-tag'>Advanced DAX</span><span class='pill-tag'>DBeaver</span><span class='pill-tag'>MS Access</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Project 2
    st.markdown("""
    <div class='smooth-card' style='margin-top:35px;'>
        <h3>🛒 International E-Commerce Performance Analysis</h3>
        <p style='margin-bottom:20px;'>Explored a dataset of 100k transactions. Objective: Identify the structural impact of shipping fees on cart abandonment across geographical zones.</p>
        <span class='pill-tag'>Python</span><span class='pill-tag'>Plotly</span><span class='pill-tag'>EDA</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Plotly Chart Data
    data = pd.DataFrame({
        'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
        'Sales (€)': [45000, 52000, 49000, 62000, 58000, 71000],
        'Target (€)': [40000, 45000, 50000, 55000, 60000, 65000]
    })
    
    fig = px.line(data, x='Month', y=['Sales (€)', 'Target (€)'], template="plotly_white",
                  color_discrete_sequence=['#0EA5E9', '#818CF8'])
    
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=20, r=20, t=20, b=20),
        height=320,
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor='#E2E8F0')
    )
    st.plotly_chart(fig, use_container_width=True)

    # Project 3
    st.markdown("""
    <div class='smooth-card' style='margin-top:20px;'>
        <h3>🗄️ Logistics SQL Pipeline Optimization</h3>
        <p style='margin-bottom:20px;'>Complete query overhaul within an ERP database. Re-indexed tables and eliminated redundant joins, dividing weekly report processing times by two.</p>
        <span class='pill-tag'>PostgreSQL</span><span class='pill-tag'>Query Optimization</span><span class='pill-tag'>ETL</span>
    </div>
    """, unsafe_allow_html=True)

# 📝 SECTION : BLOG
elif selected == "Blog":
    st.markdown("<h2 style='font-size:32px; font-weight:700; margin-bottom:30px; color:#0F172A;'>Technical Writing & Insights</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown("""
        <div class='smooth-card'>
            <p style='color: #0284C7; font-size:13px; font-weight:600; margin-bottom:8px;'>TIME SERIES</p>
            <h3>Mastering SQL Window Functions</h3>
            <p style='margin-bottom:20px;'>Why bottleneck your engine with complex subqueries when LEAD, LAG, and OVER can solve sequential analytics natively and efficiently?</p>
            <a href='#' style='color: #0284C7; text-decoration: none; font-weight: 600; font-size:15px;'>Read Article →</a>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='smooth-card'>
            <p style='color: #4F46E5; font-size:13px; font-weight:600; margin-bottom:8px;'>DATA QUALITY</p>
            <h3>The Myth of Clean Datasets</h3>
            <p style='margin-bottom:20px;'>A realistic look into daily engineering operations: why data cleaning consumes 80% of your time, and how to automate edge cases using Pandas.</p>
            <a href='#' style='color: #4F46E5; text-decoration: none; font-weight: 600; font-size:15px;'>Read Article →</a>
        </div>
        """, unsafe_allow_html=True)

# ✉️ SECTION : CONTACT
elif selected == "Contact":
    st.markdown("<h2 style='font-size:32px; font-weight:700; margin-bottom:10px; color:#0F172A;'>Let's talk about data</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color:#64748B; margin-bottom:40px;'>Open to new opportunities as a Junior Data Analyst where I can drive meaningful business impact.</p>", unsafe_allow_html=True)
    
    st.markdown("<div class='smooth-card'>", unsafe_allow_html=True)
    with st.form("contact_form", clear_on_submit=True):
        col_n, col_e = st.columns(2)
        with col_n:
            nom = st.text_input("Your Name")
        with col_e:
            email = st.text_input("Your Email Address")
        message = st.text_area("Your Message")
        submit = st.form_submit_button("Send Message")
        if submit:
            st.success("✨ Message received! I will get back to you as soon as possible.")
    st.markdown("</div>", unsafe_allow_html=True)