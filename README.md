# SWYNEX – Data Cleaning and Preparation

A Python-based data preprocessing project focused on cleaning, validating, and preparing student academic performance data for further analysis.

## 📌 Project Overview

This project involves cleaning and preparing the **Student Study Habits & AI Impact on Grades** dataset obtained from Kaggle.

The dataset contains information about students' study habits, attendance, AI tool usage, sleeping patterns, previous GPA, and final examination scores.

The objective is to identify and handle missing values, detect duplicate records, validate numerical values, standardize categorical data, and generate a clean dataset suitable for further analysis.

## 📊 Dataset Information

| Attribute | Details |
|---|---|
| Dataset Name | Student Study Habits & AI Impact on Grades |
| Source | Kaggle |
| Total Records | 5,000 |
| Total Features | 8 |
| File Format | CSV |

### Features

| Column | Description |
|---|---|
| `Student_ID` | Unique student identifier |
| `Study_Hours_Per_Day` | Daily study hours |
| `Attendance_Percentage` | Student attendance percentage |
| `AI_Tools_Usage_Hours` | Hours spent using AI tools |
| `AI_Usage_Purpose` | Purpose of AI tool usage |
| `Sleep_Hours_Per_Night` | Daily sleeping hours |
| `Previous_GPA` | Previous academic GPA |
| `Final_Exam_Score` | Final examination score |

## 🛠️ Technologies Used

- **Python** – Programming language
- **Pandas** – Data manipulation and cleaning
- **NumPy** – Numerical operations
- **Google Colab** – Initial data exploration and preprocessing
- **Visual Studio Code** – Local development
- **Git & GitHub** – Version control and project hosting

## 🔍 Data Cleaning Workflow

The project follows these preprocessing steps:

1. **Data Loading:** Imported the original CSV dataset using Pandas.
2. **Data Exploration:** Examined the dataset structure, dimensions, column names, and data types.
3. **Missing Value Detection:** Identified missing values across numerical columns.
4. **Missing Value Handling:** Handled missing numerical values using appropriate statistical imputation.
5. **Invalid Value Detection:** Checked numerical columns against their valid ranges.
6. **Duplicate Detection:** Checked for duplicate rows and duplicate Student IDs.
7. **Text Cleaning:** Standardized categorical values in the `AI_Usage_Purpose` column.
8. **Data Type Validation:** Verified column data types after cleaning.
9. **Data Export:** Saved the processed dataset as a new CSV file.

## 📈 Data Cleaning Results

| Validation | Result |
|---|---:|
| Original Records | 5,000 |
| Cleaned Records | 5,000 |
| Original Columns | 8 |
| Cleaned Columns | 8 |
| Missing Values Before Cleaning | 375 |
| Missing Values After Cleaning | 0 |
| Duplicate Rows | 0 |
| Duplicate Student IDs | 0 |
| Invalid Numerical Values | 0 |

### AI Usage Categories

The dataset contains four standardized categories:

- Summarization
- Concept Understanding
- Direct Assignment Solving
- Not Used

## 📁 Project Structure

```text
SWYNEX-Data-Cleaning-Preparation/
│
├── data/
│   ├── student_study_habits_ai_impact.csv
│   └── cleaned_dataset.csv
│
├── notebooks/
│
├── src/
│   └── data_cleaning.py
│
├── .gitignore
├── README.md
├── requirements.txt
└── .venv/
```

## ⚙️ Installation and Execution

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd SWYNEX-Data-Cleaning-Preparation
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Data Cleaning Script

```bash
python src/data_cleaning.py
```

## 📂 Output

The cleaned dataset is generated at:

```text
data/cleaned_dataset.csv
```

The output retains all 5,000 student records and 8 features, with missing values handled and data validation checks completed.

## 🎯 Learning Outcomes

Through this project, the following skills are demonstrated:

- Working with real-world tabular datasets.
- Performing exploratory data analysis.
- Handling missing data.
- Detecting duplicates and invalid values.
- Cleaning and standardizing categorical variables.
- Validating data types.
- Automating data preprocessing using Python.
- Managing project files using Git and GitHub.

## 👥 Project

**Project Name:** SWYNEX – Data Cleaning and Preparation

**Domain:** Data Analytics / Data Preprocessing

**Language:** Python

**Status:** Data cleaning and preprocessing completed.