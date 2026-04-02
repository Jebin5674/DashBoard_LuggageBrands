import streamlit as st
import pandas as pd
import plotly.express as px
from sentiment_agent import generate_agent_insights


st.set_page_config(page_title="Moonshot Luggage Intelligence", layout="wide")

st.title("Luggage Market Competitive Intelligence Dashboard")
st.markdown("### Analyzing Amazon India Marketplace Signals")


try:
    df_products = pd.read_csv("data_cleaned/master_products.csv")
    df_reviews = pd.read_csv("data_cleaned/processed_reviews.csv")
except:
    st.error("Please run cleaning.py first to generate the data!")
    st.stop()


st.sidebar.header("Filters")
selected_brand = st.sidebar.multiselect("Select Brands", df_products['Brand'].unique(), default=df_products['Brand'].unique())


filtered_df = df_products[df_products['Brand'].isin(selected_brand)]


col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Products Analyzed", len(filtered_df))
with col2:

    st.metric("Average Selling Price", f"₹{filtered_df['Selling_Price'].mean():.0f}")
with col3:
    st.metric("Sentiment Health", "Positive" if df_reviews['Sentiment_Score'].mean() > 0 else "Neutral")


c1, c2 = st.columns(2)
with c1:
    st.subheader("Price Distribution by Brand")
    fig = px.box(filtered_df, x="Brand", y="Selling_Price", color="Brand")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.subheader("Customer Sentiment Analysis")

    sentiment_counts = df_reviews['Sentiment_Label'].value_counts().reset_index()
    fig2 = px.pie(sentiment_counts, values='count', names='Sentiment_Label', hole=0.4)
    st.plotly_chart(fig2, use_container_width=True)


st.markdown("---")
st.subheader("AI Agent Strategic Insights")
try:
    insights = generate_agent_insights()
    for insight in insights:
        st.info(insight)
except Exception as e:
    st.warning("Agent Insights module loading...")


st.markdown("---")
st.subheader("Product Deep-Dive")
cols = st.columns(3)
for i, row in filtered_df.iterrows():
    with cols[i % 3]:
   
        if pd.notna(row.get('Image_URL')):
            st.image(row['Image_URL'], width=150)
        st.write(f"**{row['Brand']}**")
        st.write(str(row['Title'])[:50] + "...")
        st.write(f"Price: ₹{row['Selling_Price']}")
        st.write("---")