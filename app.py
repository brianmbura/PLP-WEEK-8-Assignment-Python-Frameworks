# Import necessary libraries
import streamlit as st                 # Streamlit for building interactive web apps
import pandas as pd                     # Pandas for data manipulation
import matplotlib.pyplot as plt         # Matplotlib for plotting
import seaborn as sns                   # Seaborn for enhanced plotting aesthetics
from wordcloud import WordCloud         # WordCloud for visualizing text data

# -------------------------------
# Streamlit App Title & Description
# -------------------------------
st.title("CORD-19 Data Explorer")       # Main title of the web app
st.write("Interactive exploration of COVID-19 research papers")  # Short description

# -------------------------------
# Load and Prepare the Dataset
# -------------------------------
# Load the CORD-19 metadata CSV file into a pandas DataFrame
df = pd.read_csv('metadata.csv')

# Convert the 'publish_time' column to datetime format
# 'errors="coerce"' ensures invalid dates are converted to NaT (missing)
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract the publication year from the 'publish_time' column
df['year'] = df['publish_time'].dt.year

# Remove rows where 'title' or 'year' is missing (essential for analysis)
df_clean = df.dropna(subset=['title', 'year'])

# -------------------------------
# Sidebar: Year Filter
# -------------------------------
# Create a slider in the sidebar for selecting a range of years
year_range = st.slider(
    "Select Year Range",                  # Label for the slider
    int(df_clean['year'].min()),          # Minimum year in the dataset
    int(df_clean['year'].max()),          # Maximum year in the dataset
    (2020, 2021)                          # Default selected range
)

# Filter the DataFrame based on the selected year range
df_filtered = df_clean[
    (df_clean['year'] >= year_range[0]) &
    (df_clean['year'] <= year_range[1])
]

# -------------------------------
# Visualization 1: Publications Over Time
# -------------------------------
st.subheader("Publications by Year")     # Section title

# Count the number of papers published per year and sort by year
year_counts = df_filtered['year'].value_counts().sort_index()

# Create a figure and axis for the plot
fig, ax = plt.subplots()

# Plot a bar chart using Seaborn
sns.barplot(
    x=year_counts.index,                  # X-axis: years
    y=year_counts.values,                 # Y-axis: number of papers
    palette="viridis",                    # Color palette
    ax=ax                                 # Assign to the current axis
)

# Set axis labels
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")

# Display the plot in Streamlit
st.pyplot(fig)

# -------------------------------
# Visualization 2: Top 10 Journals
# -------------------------------
st.subheader("Top 10 Journals")          # Section title

# Count papers per journal and select top 10
top_journals = df_filtered['journal'].value_counts().head(10)

# Create a figure and axis for the plot
fig, ax = plt.subplots()

# Plot horizontal bar chart of top journals
sns.barplot(
    x=top_journals.values,               # Number of papers
    y=top_journals.index,                # Journal names
    palette="magma",                      # Color palette
    ax=ax
)

# Set axis labels
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")

# Display the plot in Streamlit
st.pyplot(fig)

# -------------------------------
# Visualization 3: Word Cloud of Paper Titles
# -------------------------------
st.subheader("Word Cloud of Paper Titles")  # Section title

# Combine all paper titles into a single string
text = " ".join(df_filtered['title'].dropna().tolist())

# Generate the word cloud
wordcloud = WordCloud(
    width=800, 
    height=400, 
    background_color='white'
).generate(text)

# Create figure and axis for the word cloud
fig, ax = plt.subplots(figsize=(15,7))
ax.imshow(wordcloud, interpolation='bilinear')  # Display the word cloud
ax.axis('off')                                 # Hide axes for aesthetics

# Display the word cloud in Streamlit
st.pyplot(fig)

# -------------------------------
# Display Sample Data
# -------------------------------
st.subheader("Sample of Dataset")        # Section title

# Show the first 20 rows of relevant columns in a table
st.dataframe(
    df_filtered[['title', 'abstract', 'year', 'journal', 'source_x']].head(20)
)
