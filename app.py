import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from konfigurator_page import render_konfigurator
from newslettery_page import render_newslettery

st.set_page_config(page_title="Marketing Dashboard", layout="wide", page_icon="📊")

# ── CSS pro čistý, čitelný design s bílým pozadím ──────────────────────────────

st.markdown("""
<style>
    /* Globální styl – bílé pozadí */
    html, body, [class*="css"], .stApp {
        background-color: #FFFFFF !important;
        color: #31333F !important;
    }
    
    /* Všechny texty – tmavě šedé/černé */
    h1, h2, h3, h4, h5, h6, p, span, label, div, li {
        color: #31333F !important;
    }
    
    /* Sidebar – jemně šedé pozadí, tmavý text */
    [data-testid="stSidebar"] {
        background-color: #F5F5F5 !important;
    }
    
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p {
        color: #31333F !important;
    }
    
    /* Number input – tmavý text */
    [data-testid="stNumberInput"] input {
        color: #31333F !important;
        background-color: #FFFFFF !important;
        border: 1px solid #CCCCCC !important;
    }
    
    /* Radio button – tmavý text */
    [data-testid="stRadio"] {
        color: #31333F !important;
    }
    
    /* Metriky – čtvrtletní karty */
    div[data-testid="metric-container"] {
        border-radius: 12px !important;
        padding: 20px !important;
        border: 2px solid !important;
        background-color: #FFFFFF !important;
    }
    
    div[data-testid="metric-container"] label {
        color: #31333F !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
    }
    
    div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
        color: #31333F !important;
        font-size: 2.2rem !important;
        font-weight: bold !important;
    }
    
    /* Tabulky – čistý design */
    [data-testid="dataframe"] {
        background-color: #FFFFFF !important;
    }
    
    [data-testid="dataframe"] th {
        background-color: #F0F0F0 !important;
        color: #31333F !important;
        font-weight: bold !important;
    }
    
    [data-testid="dataframe"] td {
        color: #31333F !important;
        background-color: #FFFFFF !important;
    }
    
    /* Grafy – tmavé osy a popisky */
    [data-testid="stPlotlyContainer"] {
        background-color: #FFFFFF !important;
    }
    
    /* Info box – jemně žlutý s tmavým textem, centrovaný */
    .info-box {
        background-color: #FFFACD !important;
        padding: 20px !important;
        border-radius: 8px !important;
        border-left: 4px solid #FFD700 !important;
        color: #31333F !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        text-align: center !important;
        min-height: 60px !important;
    }
    
    .info-box p, .info-box span {
        color: #31333F !important;
        margin: 0 !important;
    }
    
    /* Divider */
    hr {
        border-color: #CCCCCC !important;
    }
</style>
""", unsafe_allow_html=True)

# ── Sidebar – Hlavní navigace ────────────────────────────────────────────────

section = st.sidebar.radio(
    label="",
    options=["Konfigurátor", "PPC", "LinkedIn", "Newslettery", "Web Souhrn", "Zpětná vazba", "Souhrn data", "Reporty"]
)

st.sidebar.divider()

# ── Konfigurátor sekce ──────────────────────────────────────────────────────

if section == "Konfigurátor":
    render_konfigurator()

# ── PPC sekce ─────────────────────────────────────────────────────────────────

elif section == "PPC":
    st.write("# 📊 PPC")
    
    # Sub-navigace pro divize
    ppc_tabs = st.tabs(["Nábytek", "Haly", "SySEL", "Celkový souhrn"])
    
    with ppc_tabs[0]:
        st.header("📦 Nábytek")
        st.write("Zde se připravují data a grafy...")
    
    with ppc_tabs[1]:
        st.header("🏢 Haly")
        st.write("Zde se připravují data a grafy...")
    
    with ppc_tabs[2]:
        st.header("🔧 SySEL")
        st.write("Zde se připravují data a grafy...")
    
    with ppc_tabs[3]:
        st.header("📈 Celkový souhrn")
        st.write("Zde se připravují data a grafy...")

# ── LinkedIn sekce ────────────────────────────────────────────────────────────

elif section == "LinkedIn":
    st.write("# 💼 LinkedIn")
    
    # Sub-navigace pro divize
    linkedin_tabs = st.tabs(["Nábytek", "Haly", "SySEL", "Celkový souhrn"])
    
    with linkedin_tabs[0]:
        st.header("📦 Nábytek")
        st.write("Zde se připravují data a grafy...")
    
    with linkedin_tabs[1]:
        st.header("🏢 Haly")
        st.write("Zde se připravují data a grafy...")
    
    with linkedin_tabs[2]:
        st.header("🔧 SySEL")
        st.write("Zde se připravují data a grafy...")
    
    with linkedin_tabs[3]:
        st.header("📈 Celkový souhrn")
        st.write("Zde se připravují data a grafy...")

# ── Newslettery sekce ─────────────────────────────────────────────────────────

elif section == "Newslettery":
    render_newslettery()

# ── Web Souhrn sekce ──────────────────────────────────────────────────────────

elif section == "Web Souhrn":
    st.write("# 🌐 Web Souhrn")
    st.info("🔧 Sekce se připravuje...")

# ── Zpětná vazba sekce ────────────────────────────────────────────────────────

elif section == "Zpětná vazba":
    st.write("# 💬 Zpětná vazba")
    st.info("🔧 Sekce se připravuje...")

# ── Souhrn data sekce ─────────────────────────────────────────────────────────

elif section == "Souhrn data":
    st.write("# 📋 Souhrn data")
    st.info("🔧 Sekce se připravuje...")

# ── Reporty sekce ─────────────────────────────────────────────────────────────

elif section == "Reporty":
    st.write("# 📑 Reporty")
    
    # Sub-navigace pro reporty
    report_tabs = st.tabs(["Report Nábytek", "Report Haly", "Report SySEL"])
    
    with report_tabs[0]:
        st.header("📦 Report Nábytek")
        st.write("Zde se připravují data a grafy...")
    
    with report_tabs[1]:
        st.header("🏢 Report Haly")
        st.write("Zde se připravují data a grafy...")
    
    with report_tabs[2]:
        st.header("🔧 Report SySEL")
        st.write("Zde se připravují data a grafy...")
