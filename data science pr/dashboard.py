import streamlit as st
import requests

st.set_page_config(page_title="MIND Recommender", layout="wide")

st.title("📰 News Recommendation Engine")
st.write("Discover the latest articles tailored. Enter your seed context below:")

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Input News ID")
    news_id = st.text_input("Current News ID (e.g., N55528)", value="N55528")
    get_recs = st.button("Generate Recommendations", type="primary")

with col2:
    st.subheader("Results")
    if get_recs:
        try:
            response = requests.post("http://127.0.0.1:8000/recommend", json={"news_id": news_id})
            if response.status_code == 200:
                data = response.json().get("recommendations", [])
                if data:
                    for i, r in enumerate(data):
                        st.info(f"**{i+1}. {r['title']}**\n- Category: {r['category'].title()}", icon="🔖")
                else:
                    st.warning("No recommendations found for this ID.")
            else:
                st.error("Error communicating with the API.")
        except Exception as e:
            st.error(f"Cannot reach the API server: {e}. Is it running?")
