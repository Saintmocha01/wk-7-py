# ===============================
# Data Analysis & Visualization
# Using Pandas, Matplotlib, Seaborn
# ===============================

import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns 

# Task 1: Load and Explore the Dataset
try:
    # You can replace "iris.csv" with your own dataset path
    df = pd.read_csv("iris.csv")
    print("✅ Dataset loaded successfully!")
except FileNotFoundError:
    print("❌ File not found. Please check the path and filename.")
    exit()

# Display first few rows
print("\n--- First 5 Rows ---")
print(df.head())

# Check structure: data types and missing values
print("\n--- Data Types ---")
print(df.dtypes)

print("\n--- Missing Values ---")
print(df.isnull().sum())

# Handle missing values (fill with mean or drop)
df = df.dropna()  # or use df.fillna(df.mean())

# Task 2: Basic Data Analysis
print("\n--- Basic Statistics ---")
print(df.describe())

# Example grouping (if Iris dataset: group by 'species')
if 'species' in df.columns:
    group_mean = df.groupby('species').mean(numeric_only=True)
    print("\n--- Mean Values Grouped by Species ---")
    print(group_mean)

# Task 3: Data Visualization
plt.figure(figsize=(10, 6))

# 1. Line Chart (example: sepal length trend for first 50 rows)
plt.plot(df.index[:50], df['sepal length (cm)'][:50], marker='o', label='Sepal Length')
plt.title("Line Chart: Sepal Length Trend")
plt.xlabel("Index")
plt.ylabel("Sepal Length (cm)")
plt.legend()
plt.show()

# 2. Bar Chart (average petal length per species)
if 'species' in df.columns:
    df.groupby('species')['petal length (cm)'].mean().plot(
        kind='bar', color=['skyblue', 'orange', 'green'])
    plt.title("Bar Chart: Average Petal Length per Species")
    plt.xlabel("Species")
    plt.ylabel("Avg Petal Length (cm)")
    plt.show()

# 3. Histogram (distribution of sepal width)
plt.hist(df['sepal width (cm)'], bins=10, color='purple', edgecolor='black')
plt.title("Histogram: Sepal Width Distribution")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter Plot (Sepal Length vs Petal Length)
plt.scatter(df['sepal length (cm)'], df['petal length (cm)'],
            c='red', alpha=0.7, label='Data Points')
plt.title("Scatter Plot: Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend()
plt.show()

print("\n✅ Analysis & Visualization complete!")
