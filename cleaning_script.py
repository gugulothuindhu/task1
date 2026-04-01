import pandas as pd

# Load dataset
df = pd.read_csv('raw_data.csv')

# Drop duplicates
df = df.drop_duplicates()

# Handle missing values
df = df.fillna(method='ffill')

# Save cleaned data
df.to_csv('cleaned_data.csv', index=False)

print("Data cleaned successfully!")
