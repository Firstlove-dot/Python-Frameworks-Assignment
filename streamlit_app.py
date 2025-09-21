# streamlit_app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(layout='wide')
st.title('CORD-19 Data Explorer (sample)')
st.write('Simple exploration of the synthetic sample dataset.')

DATA_PATH = Path('cord19_sample/metadata_sample.csv')

@st.cache_data
def load_data(path):
    return pd.read_csv(path, parse_dates=['publish_time'])

data = load_data(DATA_PATH)

st.sidebar.header('Filters')
if 'publish_time' in data.columns and data['publish_time'].notna().any():
    min_year = int(data['publish_time'].dt.year.min())
    max_year = int(data['publish_time'].dt.year.max())
    year_range = st.sidebar.slider('Select year range', min_year, max_year, (min_year, max_year))
    mask = (data['publish_time'].dt.year >= year_range[0]) & (data['publish_time'].dt.year <= year_range[1])
else:
    mask = pd.Series([True] * len(data))

filtered = data[mask]

st.subheader('Publications by year (filtered)')
if 'publish_time' in filtered.columns:
    year_counts = filtered['publish_time'].dt.year.value_counts().sort_index()
    fig, ax = plt.subplots()
    ax.bar(year_counts.index.astype(int), year_counts.values)
    ax.set_xlabel('Year')
    ax.set_ylabel('Number of publications')
    st.pyplot(fig)
else:
    st.write('No publish_time data available.')

st.subheader('Top journals (filtered)')
if 'journal' in filtered.columns:
    top_j = filtered['journal'].fillna('Unknown').value_counts().head(15)
    fig, ax = plt.subplots(figsize=(8,4))
    top_j.plot.bar(ax=ax)
    st.pyplot(fig)
else:
    st.write("No 'journal' column found in dataset.")

st.subheader('Sample of data (first 50 rows)')
st.dataframe(filtered.head(50))
