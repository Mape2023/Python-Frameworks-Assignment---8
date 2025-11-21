import pandas as pd

# Update path if needed
file_path = 'metadata.csv'

# Load the dataset
df = pd.read_csv(file_path)

# 1. Check DataFrame dimensions
print("DataFrame Dimensions (rows, columns):", df.shape)

# 2. Identify data types of each column
print("\nData Types of Each Column:\n", df.dtypes)

# 3. Check for missing values in important columns
important_columns = ['cord_uid', 'title', 'abstract', 'publish_time', 'journal']
print("\nMissing Values in Important Columns:\n", df[important_columns].isnull().sum())

# 4. Generate basic statistics for numerical columns
print("\nBasic Statistics for Numerical Columns:\n", df.describe())