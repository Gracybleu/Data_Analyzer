# Import necessary libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------
# Task 1: Load and Explore the Dataset
# ---------------------------------

try:
    # Load iris dataset directly from seaborn
    df = sns.load_dataset("iris")
    print("Dataset loaded successfully!\n")
    
    # Display first 5 rows
    print("First five rows of the dataset:")
    print(df.head(), "\n")
    
    # Info about dataset
    print("Dataset Info:")
    print(df.info(), "\n")
    
    # Check for missing values
    print("Missing Values in Each Column:")
    print(df.isnull().sum(), "\n")
    
    # Clean missing values if any (Iris has none)
    # df = df.dropna() or df.fillna(method="ffill")
    
except Exception as e:
    print(f"An error occurred: {e}")

# ---------------------------------
# Task 2: Basic Data Analysis
# ---------------------------------

print("Statistical Summary of Numerical Columns:")
print(df.describe(), "\n")

# Group by species and compute mean
print("Mean of numerical features grouped by species:")
group_means = df.groupby("species").mean()
print(group_means, "\n")

# Observation
print("Observation: Iris-virginica tends to have the largest petal length and width on average.")

# ---------------------------------
# Task 3: Data Visualization
# ---------------------------------

sns.set_style("whitegrid")

# 1. Line chart (sepal length across samples)
plt.figure(figsize=(8,5))
plt.plot(df.index, df["sepal_length"], label="Sepal Length")
plt.title("Line Chart: Sepal Length Across Samples")
plt.xlabel("Sample Index")
plt.ylabel("Sepal Length (cm)")
plt.legend()
plt.show()

# 2. Bar chart (average petal length per species)
plt.figure(figsize=(8,5))
sns.barplot(x="species", y="petal_length", data=df, estimator="mean")
plt.title("Bar Chart: Average Petal Length by Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")
plt.show()

# 3. Histogram (distribution of sepal width)
plt.figure(figsize=(8,5))
plt.hist(df["sepal_width"], bins=15, color="skyblue", edgecolor="black")
plt.title("Histogram: Distribution of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter plot (sepal length vs petal length)
plt.figure(figsize=(8,5))
sns.scatterplot(x="sepal_length", y="petal_length", hue="species", data=df)
plt.title("Scatter Plot: Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title="Species")
plt.show()