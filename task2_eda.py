import pandas as pd

# Use the cleaned dataset from Task 1
data = pd.read_csv("cleaned_data.csv")
print("First five rows:")
print(data.head())

print("\\nDataset shape (rows, columns):")
print(data.shape)

print("\\nColumn information:")
data.info()

print("\\nSummary statistics:")
print(data.describe(include="all"))

print("\\nMean of numerical columns:")
print(data.select_dtypes(include="number").mean())

print("\\nMedian of numerical columns:")
print(data.select_dtypes(include="number").median())

print("\\nMode of columns:")
print(data.mode().iloc[0])

print("\\nStandard deviation of numerical columns:")
print(data.select_dtypes(include="number").std())

print("\\nCorrelation between numerical columns:")
print(data.select_dtypes(include="number").corr())