import pandas as pd
from collections import Counter
import re

# Load enriched dataset
df = pd.read_csv('metadata_enriched.csv')

# 1. Count papers by publication year
papers_by_year = df['publish_year'].value_counts().sort_index()
print("\nPapers by Year:\n", papers_by_year)

# 2. Identify top journals publishing COVID-19 research
top_journals = df['journal'].value_counts().head(10)
print("\nTop Journals:\n", top_journals)

# 3. Find most frequent words in titles
all_titles = ' '.join(df['title'].dropna().astype(str))
words = re.findall(r'\b\w+\b', all_titles.lower())
stopwords = set(['the', 'and', 'of', 'in', 'to', 'for', 'a', 'on', 'with', 'covid', '19'])
filtered_words = [word for word in words if word not in stopwords]
word_freq = Counter(filtered_words).most_common(20)
print("\nMost Frequent Words in Titles:\n", word_freq)