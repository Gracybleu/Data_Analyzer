# Analyzing Data with Pandas and Visualizing Results with Matplotlib

## Objective
This project demonstrates how to:
- Load and analyze a dataset using **pandas** in Python.
- Create simple plots and charts with **matplotlib** (and **seaborn** for style).
- Perform basic statistical exploration, grouping, and visualization.

---

## Tasks Covered

### Task 1: Load and Explore the Dataset
- Used the **Iris dataset** from `seaborn.load_dataset("iris")`.
- Converted it to a Pandas DataFrame (already comes in that format).
- Displayed the first rows with `.head()`.
- Inspected data types and missing values with `.info()` and `.isnull().sum()`.
- Cleaned data (not necessary for Iris, but demonstrated).

### Task 2: Basic Data Analysis
- Computed descriptive statistics with `.describe()`.
- Grouped data by species and calculated mean values using `.groupby()`.
- Highlighted patterns (e.g., Iris-virginica has the largest petal length on average).

### Task 3: Data Visualization
Created 4 visualizations:
1. **Line Chart** – Sepal length across samples.  
2. **Bar Chart** – Average petal length by species.  
3. **Histogram** – Distribution of sepal width.  
4. **Scatter Plot** – Relationship between sepal length and petal length, colored by species.

---

## Requirements
Install dependencies with:

```bash
pip install pandas matplotlib seaborn
```

---

## How to Run
Run the script:

```bash
python analyze_pandas_matplotlib.py
```

The program will:
1. Load the dataset.
2. Print summaries and insights.
3. Show 4 different charts.

---

## Project Structure
```
.
├── analyze_pandas_matplotlib.py   # Main script
├── README.md                      # Documentation
```

---

## Observations
- Iris-setosa generally has smaller petal measurements.  
- Iris-virginica has the largest petals overall.  
- Clear separation between species can be seen in scatter plots, useful for classification tasks.  
