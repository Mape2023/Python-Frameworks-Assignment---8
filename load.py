import pandas as pd

# Load metadata.csv
df = pd.read_csv('metadata.csv')

# Display first few rows
print(df.head())

# Show data structure
print("\nDataFrame Info:")
print(df.info())

# Show shape
print("\nShape:", df.shape)