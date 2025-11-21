import pandas as pd

# Load cleaned dataset
df = pd.read_csv('metadata_cleaned.csv')

# 1. Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# 2. Extract year for time-based analysis
df['publish_year'] = df['publish_time'].dt.year

# 3. Create abstract word count column
df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()))

# Show sample
print(df[['publish_time', 'publish_year', 'abstract_word_count']].head())

# Save enriched dataset
df.to_csv('metadata_enriched.csv', index=False)
print("Enriched dataset saved as metadata_enriched.csv")