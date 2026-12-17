import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("cleaned_data.csv")
sns.set_theme(style="whitegrid")

# 1. Histogram: distribution of Marks
if "Marks" in data.columns:
    plt.figure(figsize=(7, 5))
    sns.histplot(data["Marks"], bins=8, kde=True)
    plt.title("Distribution of Marks")
    plt.xlabel("Marks")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("marks_histogram.png")
    plt.show()

# 2. Bar plot: average Marks by Department
if {"Department", "Marks"}.issubset(data.columns):
    plt.figure(figsize=(7, 5))
    sns.barplot(data=data, x="Department", y="Marks", errorbar=None)
    plt.title("Average Marks by Department")
    plt.xlabel("Department")
    plt.ylabel("Average Marks")
    plt.tight_layout()
    plt.savefig("department_barplot.png")
    plt.show()

# 3. Scatter plot: Age versus Marks
if {"Age", "Marks"}.issubset(data.columns):
    plt.figure(figsize=(7, 5))
    sns.scatterplot(data=data, x="Age", y="Marks")
    plt.title("Age vs Marks")
    plt.xlabel("Age")
    plt.ylabel("Marks")
    plt.tight_layout()
    plt.savefig("age_marks_scatter.png")
    plt.show()

# 4. Boxplot: Marks by Department
if {"Department", "Marks"}.issubset(data.columns):
    plt.figure(figsize=(7, 5))
    sns.boxplot(data=data, x="Department", y="Marks")
    plt.title("Marks by Department")
    plt.xlabel("Department")
    plt.ylabel("Marks")
    plt.tight_layout()
    plt.savefig("marks_boxplot.png")
    plt.show()

# 5. Line chart: row-wise Marks trend (if Marks exists)
if "Marks" in data.columns:
    plt.figure(figsize=(7, 5))
    plt.plot(range(1, len(data) + 1), data["Marks"], marker="o")
    plt.title("Marks by Record")
    plt.xlabel("Record Number")
    plt.ylabel("Marks")
    plt.tight_layout()
    plt.savefig("marks_line_chart.png")
    plt.show()

print("Charts saved as PNG image files.")