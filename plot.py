import pandas as pd
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import re
from collections import Counter

# Load enriched dataset
df = pd.read_csv('metadata_enriched.csv')

# Ensure publish_year exists
if 'publish_year' not in df.columns:
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['publish_year'] = df['publish_time'].dt.year

# 1. Plot number of publications over time
papers_by_year = df['publish_year'].value_counts().sort_index()
fig_year = px.line(x=papers_by_year.index, y=papers_by_year.values,
                   labels={'x': 'Publication Year', 'y': 'Number of Papers'},
                   title='Number of Publications Over Time')
fig_year.show()

# 2. Bar chart of top publishing journals
top_journals = df['journal'].value_counts().head(10)
fig_journals = px.bar(x=top_journals.index, y=top_journals.values,
                       labels={'x': 'Journal', 'y': 'Paper Count'},
                       title='Top 10 Publishing Journals')
fig_journals.show()

# 3. Generate word cloud of paper titles
all_titles = ' '.join(df['title'].dropna().astype(str))
words = re.findall(r'\b\w+\b', all_titles.lower())
stopwords = set(['the', 'and', 'of', 'in', 'to', 'for', 'a', 'on', 'with', 'covid', '19'])
filtered_words = [word for word in words if word not in stopwords]
word_freq = Counter(filtered_words)

wordcloud = WordCloud(width=800, height=400, background_color='white').generate_from_frequencies(word_freq)
plt.figure(figsize=(10, 5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud of Paper Titles')
plt.show()

# 4. Plot distribution of paper counts by source
if 'source_x' in df.columns:
    source_counts = df['source_x'].value_counts().head(10)
    fig_source = px.bar(x=source_counts.index, y=source_counts.values,
                        labels={'x': 'Source', 'y': 'Paper Count'},
                        title='Top Sources of Papers')
    fig_source.show()