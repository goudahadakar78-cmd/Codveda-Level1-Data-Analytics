import pandas as pd

# Load the raw CSV file
data = pd.read_csv("Codveda_Level1_Data_Analytics/raw_data.csv")
print("Original data:")
print(data)
print("\\nMissing values before cleaning:")
print(data.isnull().sum())

# Remove duplicate rows
data = data.drop_duplicates()

# Standardize text/category columns
for column in data.select_dtypes(include="object").columns:
    data[column] = data[column].astype("string").str.strip()
if "Department" in data.columns:
    data["Department"] = data["Department"].str.upper()

# Convert date columns when present
for column in data.columns:
    if "date" in column.lower():
        data[column] = pd.to_datetime(data[column], errors="coerce", dayfirst=True)

# Fill missing numerical values with the median
numeric_columns = data.select_dtypes(include="number").columns
for column in numeric_columns:
    data[column] = data[column].fillna(data[column].median())

# Fill missing categorical/text values with the mode
categorical_columns = data.select_dtypes(include=["object", "string"]).columns
for column in categorical_columns:
    mode_values = data[column].mode(dropna=True)
    if not mode_values.empty:
        data[column] = data[column].fillna(mode_values.iloc[0])

# Save cleaned dataset
data.to_csv("cleaned_data.csv", index=False)

print("\\nMissing values after cleaning:")
print(data.isnull().sum())
print("\\nCleaned data:")
print(data)
print("\\nCleaned dataset saved as cleaned_data.csv")