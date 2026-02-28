import streamlit as st
import pandas as pd
import psycopg2
import time
import plotly.express as px
import numpy as np

# Page Config
st.set_page_config(page_title="KYBR AI Elite Analytics", page_icon="💎", layout="wide")

# --- ADVANCED CUSTOM CSS ---
st.markdown("""
<style>
    /* Dark Glassmorphism Theme */
    .stApp {
        background: radial-gradient(circle at top right, #1a1f35, #080a12);
        color: #e2e8f0;
    }
    
    /* Custom Card Styling */
    div[data-testid="metric-container"] {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        backdrop-filter: blur(20px);
        padding: 20px !important;
        border-radius: 20px !important;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3) !important;
        transition: all 0.4s ease;
    }
    
    div[data-testid="metric-container"]:hover {
        border: 1px solid #00ffcc !important;
        transform: translateY(-8px);
        box-shadow: 0 15px 40px rgba(0, 255, 204, 0.15) !important;
    }

    /* AI Insight Card */
    .ai-card {
        background: linear-gradient(135deg, rgba(0, 255, 204, 0.1) 0%, rgba(0, 150, 255, 0.05) 100%);
        border: 1px solid rgba(0, 255, 204, 0.3);
        padding: 25px;
        border-radius: 20px;
        margin: 20px 0;
        backdrop-filter: blur(15px);
    }
    
    .anomaly-alert {
        background: linear-gradient(135deg, rgba(255, 75, 75, 0.15) 0%, rgba(255, 0, 0, 0.05) 100%);
        border-left: 6px solid #ff4b4b;
        padding: 15px;
        border-radius: 12px;
        font-weight: 500;
    }

    /* Headers */
    h1, h2, h3 { font-family: 'Inter', sans-serif; letter-spacing: -0.5px; }
    .neon-text { color: #00ffcc; text-shadow: 0 0 15px rgba(0, 255, 204, 0.5); }
</style>
""", unsafe_allow_html=True)

# DATABASE CONNECTION (APNA NEON LINK YAHAN DALAIN)
DB_URL = "postgresql://neondb_owner:npg_J9zgLMF5pVod@ep-snowy-sea-aihh1la4-pooler.c-4.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

def load_data():
    try:
        conn = psycopg2.connect(DB_URL)
        df = pd.read_sql("SELECT * FROM crypto_market ORDER BY market_cap DESC;", conn)
        conn.close()
        return df
    except Exception as e:
        st.error(f"Database error: {e}")
        return pd.DataFrame()

# Main Header
st.markdown("<h1 style='text-align: center; font-size: 3rem;'><span class='neon-text'>KYBR</span> ELITE ANALYTICS</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #a0aec0; margin-bottom: 50px;'>Advanced ETL Pipeline with Statistical AI Anomaly Detection</p>", unsafe_allow_html=True)

df = load_data()

if not df.empty:
    # --- AI LOGIC: Z-SCORE ANOMALY DETECTION ---
    mean_v = df['volatility_score'].mean()
    std_v = df['volatility_score'].std()
    df['z_score'] = (df['volatility_score'] - mean_v) / std_v
    anomalies = df[df['z_score'] > 2.5] # 2.5 is more conservative for Elite look

    # Metrics Section
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total M-Cap", f"${df['market_cap'].sum()/1e12:.2f}T")
    with col2:
        st.metric("Top Gainer", f"{df['price_change_24h'].max():.1f}%")
    with col3:
        st.metric("AI Anomaly Status", "DETECTED" if not anomalies.empty else "STABLE")
    with col4:
        st.metric("Avg Volatility", f"{mean_v/1e6:.1f}M")

    # --- AI INTELLIGENCE PANEL ---
    st.write("")
    with st.container():
        st.markdown("<div class='ai-card'>", unsafe_allow_html=True)
        st.subheader("🔍 Statistical AI Insight Engine")
        
        if not anomalies.empty:
            st.markdown(f"<div class='anomaly-alert'>⚠️ <b>HIGH VOLATILITY ALERT:</b> AI has detected {len(anomalies)} anomalies in current trading patterns. These assets are behaving outside the normal standard deviation range.</div>", unsafe_allow_html=True)
            st.write("")
            st.dataframe(anomalies[['name', 'symbol', 'current_price', 'z_score']].style.background_gradient(cmap='Reds', subset=['z_score']))
        else:
            st.markdown("<div style='color: #00ffcc;'>✅ <b>AI ANALYSIS:</b> Current market data follows Gaussian distribution patterns. No significant outliers detected.</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # Charts Section
    st.write("---")
    l_col, r_col = st.columns([1, 1])
    
    with l_col:
        st.markdown("#### Market Dominance (M-Cap)")
        fig_bar = px.bar(df.head(10), x='symbol', y='market_cap', 
                         color='market_cap', color_continuous_scale='Tealgrn')
        fig_bar.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", 
                              font_color="#e2e8f0", showlegend=False)
        st.plotly_chart(fig_bar, use_container_width=True)

    with r_col:
        st.markdown("#### AI Risk Analysis (Price vs Volatility)")
        fig_scatter = px.scatter(df, x='current_price', y='volatility_score', 
                                 size='market_cap', color='z_score', 
                                 hover_name='name', color_continuous_scale='Portland')
        fig_scatter.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", 
                                  font_color="#e2e8f0")
        st.plotly_chart(fig_scatter, use_container_width=True)

else:
    st.info("🔄 ETL Pipeline is refreshing the database. Please wait...")

# Auto Refresh
time.sleep(60)
st.rerun()

