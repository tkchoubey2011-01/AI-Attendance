import streamlit as st

def style_background_home():
    st.markdown("""
        <style>
            .stApp {
                background: #5865F2 !important;
            }
            .stApp div[data-testid="stColumn"] {
                background-color: #E0E3FF !important;
                padding: 2.5rem !important;
                border-radius: 5rem !important;
            }
        </style>  
        """, unsafe_allow_html=True)

def style_background_dashboard():
    st.markdown("""
        <style>
            .stApp {
                background: #E0E3FF !important;
            }
        </style>  
        """, unsafe_allow_html=True)

def style_base_layout():
    st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

            /* Hide Top Bar of streamlit */
            #MainMenu, footer, header, div[data-testid="stHeader"] {
                visibility: hidden !important;
                display: none !important;
            }
                
            .block-container {
                padding-top: 1.5rem !important;    
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height: 1.1 !important; 
                margin-bottom: 0rem !important;
            }

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height: 0.9 !important;
                margin-bottom: 0rem !important;
            }
                
            h3, h4, p, label {
                font-family: 'Outfit', sans-serif !important;    
            }

            div[data-testid*="stBaseButton"] button {
                border-radius: 1.5rem !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }

            /* Primary buttons (Standard/Blue action style overrides) */
            div[data-testid="stBaseButton-primary"] button {
                background-color: #5865F2 !important;
                color: white !important;
            }

            /* Secondary buttons (Pink style overrides) */
            div[data-testid="stBaseButton-secondary"] button {
                background-color: #EB459E !important;
                color: white !important;
            }

            /* Hover interactive effect states */
            div[data-testid*="stBaseButton"] button:hover {
                transform: scale(1.05) !important;
            }
        </style>  
        """, unsafe_allow_html=True)