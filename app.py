import streamlit as st
import pandas as pd
import psycopg2
import time
import plotly.express as px

# Page layout aur tab design
st.set_page_config(page_title="Crypto Analytics Pro", page_icon="⚡", layout="wide", initial_sidebar_state="collapsed")

# --- CUSTOM CSS FOR MODERN UI ---
st.markdown("""
<style>
    /* Dark Theme Background */
    .stApp {
        background-color: #0b0f19;
        color: #FAFAFA;
    }
    /* KPI Cards Styling (Glassmorphism & Hover Effect) */
    div[data-testid="metric-container"] {
        background: linear-gradient(145deg, rgba(255,255,255,0.05) 0%, rgba(255,255,255,0.01) 100%);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 20px;
        border-radius: 16px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2);
        backdrop-filter: blur(10px);
        transition: all 0.3s ease-in-out;
    }
    div[data-testid="metric-container"]:hover {
        transform: translateY(-5px);
        border: 1px solid #00ffcc;
        box-shadow: 0 8px 32px 0 rgba(0, 255, 204, 0.2);
    }
    /* Streamlit ka apna header/footer chupana */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Font colors custom */
    div[data-testid="stMetricLabel"] {
        color: #a0aec0 !important;
        font-weight: 600;
    }
    div[data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-weight: 800;
    }
</style>
""", unsafe_allow_html=True)

# YAHAN APNA NEON DATABASE LINK LAZMI PASTE KAREIN
DB_URL = "postgresql://neondb_owner:npg_J9zgLMF5pVod@ep-snowy-sea-aihh1la4-pooler.c-4.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

def load_data():
    try:
        conn = psycopg2.connect(DB_URL)
        query = "SELECT * FROM crypto_market ORDER BY market_cap DESC;"
        df = pd.read_sql(query, conn)
        conn.close()
        return df
    except Exception as e:
        st.error(f"Database error: {e}")
        return pd.DataFrame()

# Header Section
st.markdown("<h1 style='text-align: center; color: #00ffcc; font-weight: 800; margin-bottom: 0px;'>⚡ Live Crypto Analytics</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #a0aec0; font-size: 16px;'>Real-time market data powered by Python ETL • Auto-refreshing every 60s</p>", unsafe_allow_html=True)
st.write("")
st.write("")

df = load_data()

if not df.empty:
    total_market_cap = df['market_cap'].sum()
    highest_gainer = df.loc[df['price_change_24h'].idxmax()]
    most_volatile = df.loc[df['volatility_score'].idxmax()]
    avg_price = df['current_price'].mean()

    # KPI Cards Row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Market Cap", f"${total_market_cap / 1e9:,.2f}B")
    with col2:
        st.metric(f"Top Gainer ({highest_gainer['symbol'].upper()})", f"+{highest_gainer['price_change_24h']:.2f}%")
    with col3:
        st.metric(f"Most Volatile ({most_volatile['symbol'].upper()})", f"Score: {most_volatile['volatility_score'] / 1e9:,.1f}B")
    with col4:
        st.metric("Avg Price (Top 20)", f"${avg_price:,.2f}")

    st.write("<br><br>", unsafe_allow_html=True)

    # --- ADVANCED PLOTLY CHARTS ---
    col5, col6 = st.columns(2)
    
    with col5:
        st.markdown("<h4 style='color: #e2e8f0; margin-bottom: 20px;'>Market Cap Distribution</h4>", unsafe_allow_html=True)
        # Modern Gradient Bar Chart
        fig_bar = px.bar(df.head(10), x='symbol', y='market_cap', 
                         color='price_change_24h', 
                         color_continuous_scale='Tealgrn',
                         template='plotly_dark')
        fig_bar.update_layout(margin=dict(l=0, r=0, t=0, b=0), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", coloraxis_showscale=False)
        st.plotly_chart(fig_bar, use_container_width=True)
        
    with col6:
        st.markdown("<h4 style='color: #e2e8f0; margin-bottom: 20px;'>24h Price Change Trend</h4>", unsafe_allow_html=True)
        # Modern Area Chart (Neon Cyan)
        fig_line = px.area(df, x='symbol', y='price_change_24h', 
                           markers=True, color_discrete_sequence=['#00ffcc'],
                           template='plotly_dark')
        fig_line.update_layout(margin=dict(l=0, r=0, t=0, b=0), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        fig_line.update_traces(fillcolor='rgba(0, 255, 204, 0.2)')
        st.plotly_chart(fig_line, use_container_width=True)

else:
    st.warning("Data fetch ho raha hai, please wait...")

# Auto Refresh Logic
time.sleep(60)
st.rerun()