import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# LOAD AND EXPLORE CSV USING PANDAS
df = pd.read_csv("data/students.csv")
print(df.head(5))

print(df.tail(5))

print(df)

print(df.shape)

print(df.columns)
# DATASET INFORMATION
df.info()
print(df.describe())

print(df.dtypes)

print(df.isnull())

print(df.isnull().sum())
# DATASET CLEANING
print(df.duplicated())

print(df.duplicated().sum())

df = df.drop_duplicates()

print(df.duplicated().sum())

print(df)

print(df.duplicated())

print(df)

print(df.isnull())

print(df.isnull().sum())

print(df.isnull().sum().sum())

# DATA ANALYSIS
print(df["Maths"].mean())

print(df["Maths"].median())

print(df["Maths"].max())

print(df["Maths"].min())

print(df.groupby("Department")["Maths"].mean())

print(df.groupby("Department")[["Maths", "Science", "English"]].mean())


print(df.sort_values(by="Maths", ascending=False).head(5))

df["Total"] = df[["Maths", "Science", "English"]].sum(axis=1)
print(df.head())
print(df.columns)
df["Percentage"] = df["Total"] / 300 * 100
print(df.head())


# DATA VISUALIZATION:
"1.BAR CHARTS"
subjects = ["Maths", "Science", "English"]
average = [df["Maths"].mean(), df["Science"].mean(), df["English"].mean()]
plt.bar(subjects, average)
plt.title("AVERAGE MARKS BY SUBJECTS")
plt.xlabel("SUBJECTS")
plt.ylabel("AVERAGE MARKS")
plt.savefig("Visualizations/average_marks.png")
plt.show()

"2.SCATTER PLOTS"
plt.scatter(df["Study_Hours"], df["Maths"], alpha=0.3, s=50)
plt.title("STUDY HOURS VS MARKS")
plt.xlabel("STUDY HOURS")
plt.ylabel("MATHS MARKS")
plt.savefig("Visualizations/Study_hours_vs_Maths_marks.png")
plt.show()


"3.HEATMAPS"
correlation = df.corr(numeric_only=True)
sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("STUDENT PERFORMANCE CORRELATION HEATMAP")
plt.savefig("Visualizations/Correlation_heatmap.png")
plt.show()
