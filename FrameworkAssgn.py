
#Step 1: Data Loading and Exploration
# data_analysis.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('metadata.csv')

# Inspect the dataset
print("Dataset Shape:", df.shape)
print("\nFirst 5 rows:\n", df.head())
print("\nData Info:\n")
print(df.info())
print("\nMissing Values per Column:\n", df.isnull().sum())


# Step 2: Data Cleaning and Preprocessing
# Focus on relevant columns
# Convert 'publish_time' to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year from publication date
df['year'] = df['publish_time'].dt.year

# Handle missing values
# Drop rows where 'title' or 'year' is missing
df_clean = df.dropna(subset=['title', 'year'])

# Create new column: abstract word count
df_clean['abstract_word_count'] = df_clean['abstract'].fillna("").apply(lambda x: len(str(x).split()))

#Step 3: Data Analysis and Visualization
# Distribution of publications over the years

year_counts = df_clean['year'].value_counts().sort_index()

plt.figure(figsize=(10,5))
sns.barplot(x=year_counts.index, y=year_counts.values, palette="viridis")
plt.title("Number of Publications per Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

# Top 10 journals publishing COVID-19 research

top_journals = df_clean['journal'].value_counts().head(10)

plt.figure(figsize=(10,5))
sns.barplot(x=top_journals.values, y=top_journals.index, palette="magma")
plt.title("Top 10 Journals Publishing COVID-19 Research")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.show()

# Word cloud of paper titles
from wordcloud import WordCloud

text = " ".join(df_clean['title'].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)

plt.figure(figsize=(15,7))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title("Word Cloud of Paper Titles")
plt.show()

#Distribution of Papers by Source
top_sources = df_clean['source_x'].value_counts().head(10)

plt.figure(figsize=(10,5))
sns.barplot(x=top_sources.values, y=top_sources.index, palette="coolwarm")
plt.title("Top Sources of Papers")
plt.xlabel("Number of Papers")
plt.ylabel("Source")
plt.show()

