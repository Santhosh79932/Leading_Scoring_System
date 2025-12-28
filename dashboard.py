import streamlit as st
import pandas as pd
import joblib
import sqlite3
import plotly.express as px

# --- PAGE CONFIG ---
st.set_page_config(page_title="Lead Scoring Dashboard", layout="wide")
st.title("🎯 AI-Driven Lead Scoring Dashboard")

# --- LOAD DATA & MODEL ---
@st.cache_resource
def load_assets():
    model = joblib.load('lead_model.pkl')
    conn = sqlite3.connect('business_data.db')
    df = pd.read_sql_query("SELECT * FROM leads", conn)
    conn.close()
    return model, df

model, df = load_assets()

# --- SIDEBAR: NEW LEAD PREDICTION ---
st.sidebar.header("Predict New Lead")
pv = st.sidebar.number_input("Page Views", min_value=0, value=5)
tos = st.sidebar.number_input("Time on Site (mins)", min_value=0.0, value=2.0)
ec = st.sidebar.number_input("Email Clicks", min_value=0, value=1)
dw = st.sidebar.selectbox("Downloaded Whitepaper?", [0, 1])

if st.sidebar.button("Score Lead"):
    input_df = pd.DataFrame([[pv, tos, ec, dw]], 
                            columns=['page_views', 'time_on_site', 'email_clicks', 'downloaded_whitepaper'])
    prob = model.predict_proba(input_df)[0][1]
    
    st.sidebar.write("---")
    if prob > 0.7:
        st.sidebar.error(f"High Priority Lead: {prob:.2%}")
    else:
        st.sidebar.info(f"Low Priority Lead: {prob:.2%}")

# --- MAIN DASHBOARD: ANALYTICS ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("Conversion Distribution")
    fig = px.pie(df, names='converted', title='Total Converted vs Not Converted',
                 color_discrete_sequence=['#EF553B', '#636EFA'])
    st.plotly_chart(fig)

with col2:
    st.subheader("Engagement vs conversion")
    fig2 = px.scatter(df, x='page_views', y='time_on_site', color='converted',
                     title='Page Views vs Time on Site')
    st.plotly_chart(fig2)

st.subheader("Raw Data from SQL Database")
st.dataframe(df.head(10), use_container_width=True)