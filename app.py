import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load the dataset (sample for performance)
df = pd.read_csv("metadata.csv", nrows=2000)
df['year'] = pd.to_datetime(df['publish_time'], errors="coerce").dt.year

# App title
st.title("CORD-19 Data Explorer")
st.write("An interactive app to explore COVID-19 research papers")

# --- Year Range Filter ---
min_year = int(df['year'].min())
max_year = int(df['year'].max())

year_range = st.slider("Select year range:", min_year, max_year, (min_year, max_year))

# Filter the data
filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# --- Visualization: Publications per Year ---
papers_per_year = filtered['year'].value_counts().sort_index()

st.subheader("Publications Over Time")
fig, ax = plt.subplots()
papers_per_year.plot(kind="bar", ax=ax)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)
# --- Visualization: Top Journals ---
st.subheader("Top Journals Publishing COVID-19 Research")

top_journals = filtered['journal'].value_counts().head(10)

fig, ax = plt.subplots()
top_journals.plot(kind="barh", ax=ax)
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")
st.pyplot(fig)
# --- Visualization: Word Cloud of Titles ---
st.subheader("Most Common Words in Paper Titles")

# Combine all titles into one string
titles = " ".join(filtered['title'].dropna().astype(str))

if titles:  # only if there are titles
    wordcloud = WordCloud(width=800, height=400, background_color="white").generate(titles)
    
    fig, ax = plt.subplots(figsize=(10,5))
    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)
else:
    st.write("No titles available for the selected year range.")