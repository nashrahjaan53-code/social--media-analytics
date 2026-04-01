"""Social Media Dashboard"""
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📱 Social Media Analytics")
df = pd.read_csv('data/posts.csv')

col1, col2, col3 = st.columns(3)
with col1: st.metric("Total Posts", len(df))
with col2: st.metric("Avg Likes", f"{df['likes'].mean():.0f}")
with col3: st.metric("Total Engagement", f"{(df['likes'] + df['shares']).sum():,}")

col1, col2 = st.columns(2)
with col1:
    fig = px.pie(df, names='sentiment', title='Sentiment Distribution')
    st.plotly_chart(fig, use_container_width=True)
with col2:
    fig = px.bar(df.groupby('sentiment')[['likes']].mean(), title='Avg Likes by Sentiment')
    st.plotly_chart(fig, use_container_width=True)
