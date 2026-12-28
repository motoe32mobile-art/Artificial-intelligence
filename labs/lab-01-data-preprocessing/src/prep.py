import pandas as pd

# Task 1: missing data
df = pd.read_csv('sample_data.csv')
print("Null counts before:")
print(df.isnull().sum())

df_dropped = df.dropna()
print("\nRows after dropna:", len(df_dropped))
print(df_dropped.head())

df_filled = df.fillna(df.mean(numeric_only=True))
df_filled['categorical_column'] = df_filled['categorical_column'].fillna('Unknown')
print("\nNull counts after:")
print(df_filled.isnull().sum())
