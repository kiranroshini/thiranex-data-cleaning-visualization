
# Thiranex – Data Cleaning and Visualization Project

## Project Overview

This project focuses on cleaning, processing, analyzing, and visualizing an employee dataset using Python.

The objective is to improve data quality, handle missing values, identify duplicate records and salary outliers, and generate meaningful insights through statistical analysis and visualizations.

## Project Objectives

- Understand the structure and quality of the raw dataset.
- Identify and handle missing values.
- Remove exact duplicate records.
- Detect potential salary outliers using the IQR method.
- Identify possible duplicate employee profiles.
- Perform statistical and department-wise analysis.
- Create visualizations to communicate key findings.
- Export the cleaned dataset and analysis results.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.9 | Core programming language |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualizations |
| OpenPyXL | Excel file handling |

## Dataset Description

The dataset contains employee information with the following columns:

- **Name:** Employee name
- **Age:** Employee age
- **Salary:** Employee salary
- **Join_Date:** Employee joining date
- **Department:** Employee department

Dataset availability: The original employee dataset and generated output files are excluded from this public repository to protect data privacy. To run the project, place the authorized Excel dataset inside the data/ folder using the filename expected by the Python code.

## Project Workflow

### 1. Data Loading
Loaded the employee dataset from an Excel file using Pandas.

### 2. Data Cleaning
- Standardized text fields by removing unnecessary spaces.
- Converted columns into appropriate data types.
- Identified missing values.
- Removed exact duplicate records.
- Filled missing Age values using department-wise median values, with an overall median fallback.
- Filled missing Salary values using the median of observed non-outlier salaries.
- Created a `Salary_Imputed` indicator to identify salaries that were filled during cleaning.

### 3. Outlier Detection
Used the Interquartile Range (IQR) method to identify unusual salary values.

- Lower bound: ₹49,306
- Upper bound: ₹94,290
- Salary outliers identified: 6

Outliers were flagged rather than automatically deleted because unusually high or low values may represent genuine employee salaries.

### 4. Duplicate Profile Identification

Created a `Possible_Duplicate_Profile` indicator using matching employee Name, Age, Join_Date, and Department values.

These records were flagged for manual verification instead of being automatically removed.

### 5. Data Analysis

Performed:
- Employee count by department.
- Average and median age.
- Average and median salary.
- Minimum and maximum salary.
- Department-wise salary comparisons.
- Salary analysis excluding flagged outliers and imputed values.

### 6. Data Visualization

Generated the following charts:

1. Department Distribution
2. Age Distribution
3. Salary Distribution
4. Department-wise Salary Comparison
5. Salary Distribution Without Outliers

## Key Results

| Metric | Result |
|---|---:|
| Original records | 43 |
| Exact duplicate records removed | 1 |
| Final records | 42 |
| Missing Age values identified | 4 |
| Missing Salary values identified | 6 |
| Salary outliers flagged | 6 |
| Possible duplicate-profile rows flagged | 18 |
| Total departments | 3 |

### Salary Analysis

| Metric | Result |
|---|---:|
| Overall average salary | ₹1,23,871.88 |
| Overall median salary | ₹70,987.50 |
| Average excluding outliers and imputed values | ₹71,267.43 |
| Median excluding outliers and imputed values | ₹70,725.00 |
| Records included in filtered analysis | 30 |

The overall average salary is influenced by unusually high salary values. Therefore, the filtered analysis provides an additional view of salaries using observed values that were not flagged as outliers.

### Department-wise Salary Analysis

Average salaries after excluding flagged outliers and imputed values:

| Department | Records Included | Average Salary |
|---|---:|---:|
| Finance | 9 | ₹64,922.22 |
| HR | 18 | ₹74,151.28 |
| IT | 3 | ₹73,000.00 |

Note: The filtered department-level results are based on different sample sizes. In particular, the IT result contains only three records.

## Project Structure

## Project Structure

```text
thiranex-data-cleaning-visualization/
│
├── main.py
├── data_cleaning.py
├── analysis.py
├── visualization.py
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** The `data/` and `outputs/` folders are created or maintained locally and are excluded from this public repository for data privacy.
## How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/kiranroshini/thiranex-data-cleaning-visualization.git
```

### Step 2: Navigate to the Project Folder

```bash
cd thiranex-data-cleaning-visualization
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Project

```bash
python main.py
```

## Output Files

The project generates:

- **final_cleaned_employee_data.xlsx:** Cleaned employee dataset.
- **department_salary_analysis.csv:** Department-wise salary analysis.
- **project_summary.txt:** Summary of data cleaning and analysis results.
- **Visualization charts:** Graphical representation of employee and salary information.

## Conclusion

This project demonstrates the practical application of Python for data cleaning, exploratory data analysis, and visualization.

It highlights the importance of handling missing values, identifying duplicates, detecting statistical outliers, and presenting meaningful insights through structured reports and visualizations.

The project was developed as part of the **Thiranex Data Cleaning and Visualization Project**.
