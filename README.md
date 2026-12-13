# QSkill CSV Data Analysis

A Python-based data analysis project developed as part of the **Python Development Internship at QSkill**.

This project uses Pandas to load, clean, and analyze student performance data from a CSV file. Matplotlib and Seaborn are used to create visualizations and identify patterns in the dataset.

## Project Overview

The project analyzes student data, including study hours, attendance, and subject marks, to understand student performance through statistical analysis and visualizations.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Project Structure

```text
QSkill-CSV-Data-Analysis/
│
├── data/
│   └── students.csv
│
├── visualizations/
│   ├── average_marks.png
│   ├── study_hours_vs_maths.png
│   └── correlation_heatmap.png
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Features

### 1. CSV Data Loading and Exploration

- Load student data using Pandas.
- Display the first and last five rows.
- Check dataset shape and column names.
- Examine dataset information and statistical summaries.

### 2. Data Cleaning

- Identify duplicate records.
- Remove duplicate records.
- Check for missing values.

### 3. Data Analysis

- Calculate average, median, maximum, and minimum Maths marks.
- Analyze average subject marks department-wise.
- Identify the top five students based on Maths marks.
- Calculate total marks and percentages.

### 4. Data Visualization

**Bar Chart — Average Marks by Subject**

Compares the average marks of Maths, Science, and English.



**Scatter Plot — Study Hours vs Maths Marks**

Shows the relationship between student's study hours and Maths marks.



**Heatmap — Student Performance Correlation**

Visualizes correlations between numerical columns in the dataset.



## Insights and Observations

1. **Bar Chart:** English has the highest average marks, while Maths has the lowest average marks among the three subjects.

2. **Scatter Plot:** As study hours increase, Maths marks generally tend to increase, indicating a positive relationship.

3. **Heatmap:** Study Hours and Attendance show a strong positive correlation in the dataset.

## Installation and Setup

1. Clone the repository:

```bash
https://github.com/Nagarajys/QSkill-CSV-Data-Analysis
```

2. Navigate to the project directory:

```bash
cd QSkill-CSV-Data-Analysis
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Run the project:

```bash
python main.py
```

## Internship Information

- **Organization:** QSkill
- **Internship:** Python Development Internship
- **Project:** CSV Data Analysis
- **Status:** Completed

## Conclusion

This project demonstrates how Python libraries can be used to perform data analysis, clean datasets, calculate statistical values, visualize relationships, and extract meaningful insights from student performance data.
