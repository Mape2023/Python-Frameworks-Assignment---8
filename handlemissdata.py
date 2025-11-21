import pandas as pd

# Load dataset
df = pd.read_csv('metadata.csv')

# 1. Identify columns with many missing values
missing_counts = df.isnull().sum()
missing_percentage = (missing_counts / len(df)) * 100
missing_summary = pd.DataFrame({
    'Missing Count': missing_counts,
    'Missing %': missing_percentage
}).sort_values(by='Missing %', ascending=False)

print("\nColumns with highest missing values:\n", missing_summary.head(10))

# 2. Drop columns with >80% missing values
cols_to_drop = missing_summary[missing_summary['Missing %'] > 80].index.tolist()
df.drop(columns=cols_to_drop, inplace=True)

# 3. Fill missing values
for col in df.columns:
    if df[col].dtype == 'object':
        df[col].fillna('Unknown', inplace=True)
    else:
        df[col].fillna(0, inplace=True)

# 4. Save cleaned dataset
df.to_csv('metadata_cleaned.csv', index=False)
print("\nCleaned dataset saved as metadata_cleaned.csv")
print("New shape:", df.shape)