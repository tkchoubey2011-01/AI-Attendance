import streamlit as st

def header_home():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"
    
    st.markdown(f"""
        <style>
            .home-header-title {{
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height: 1.2 !important;
                text-align: center !important;
                color: #E0E3FF !important;
                margin: 10px 0 0 0 !important;
            }}
        </style>
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px; margin-top:30px">
            <img src='{logo_url}' style='height:100px;' />
            <h1 class='home-header-title'>SMART<br/>CLASS</h1>
        </div>   
        """, unsafe_allow_html=True)

def header_dashboard():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"
    
    st.markdown(f"""
        <style>
            .dashboard-header-title {{
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height: 1.2 !important;
                text-align: left !important;
                color: #5865F2 !important;
                margin: 0 !important;
            }}
        </style>
        <div style="display:flex; align-items:center; justify-content:center; gap:10px">
            <img src='{logo_url}' style='height:85px;' />
            <h2 class='dashboard-header-title'>SMART<br/>CLASS</h2>
        </div>   
        """, unsafe_allow_html=True)