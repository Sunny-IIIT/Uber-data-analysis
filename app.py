import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Uber Analytics Dashboard",
    page_icon="",
    layout="wide"
)

# App Title & Description
st.title(" Uber Analytics: Decoding the Urban Pulse")
st.write(" ")

# Updated Power BI Secure Embed URL with full parameters
powerbi_url = "https://app.powerbi.com/reportEmbed?reportId=b446c7ee-b513-413b-9eae-90ced9c21959&autoAuth=true&ctid=56c1d497-700b-49cf-8f8d-3dd6b20d522f"

# Render iframe in Streamlit
st.iframe(powerbi_url, width=1200, height=800)