
"""
Data Analysis Module
Thiranex - Data Cleaning and Visualization Project

Generates statistical summaries and business insights
from the cleaned employee dataset.
"""

import pandas as pd


def generate_analysis(df):
    """Generate descriptive statistics and employee insights."""

    analysis = {}

    # 1. Dataset overview
    analysis["total_employees"] = len(df)
    analysis["total_departments"] = df["Department"].nunique()

    # 2. Department-wise employee count
    analysis["department_counts"] = (
        df["Department"].value_counts().sort_index()
    )

    # 3. Age statistics
    analysis["average_age"] = df["Age"].mean()
    analysis["median_age"] = df["Age"].median()

    
    # 4. Overall salary statistics
    analysis["average_salary"] = df["Salary"].mean()
    analysis["median_salary"] = df["Salary"].median()
    analysis["minimum_salary"] = df["Salary"].min()
    analysis["maximum_salary"] = df["Salary"].max()

   # 5. Salary analysis excluding flagged outliers and imputed values
    normal_salary = df.loc[
    (~df["Salary_Outlier"]) & (~df["Salary_Imputed"]),
    "Salary"
]

    analysis["average_salary_without_outliers"] = (
        normal_salary.mean()
    )
    analysis["median_salary_without_outliers"] = (
        normal_salary.median()
    )
    analysis["salary_records_without_outliers"] = len(
        normal_salary
    )

    # 6. Department-wise salary analysis
    analysis["department_salary"] = (
        df.groupby("Department")["Salary"]
        .agg(["count", "mean", "median", "min", "max"])
        .round(2)
    )

    # 7. Department-wise salary analysis without outliers
    normal_df = df.loc[
    (~df["Salary_Outlier"]) & (~df["Salary_Imputed"])
]
    analysis["department_salary_without_outliers"] = (
        normal_df.groupby("Department")["Salary"]
        .agg(["count", "mean", "median"])
        .round(2)
    )


    # 6. Salary outlier summary
    analysis["salary_outlier_count"] = int(
        df["Salary_Outlier"].sum()
    )

    # 7. Possible duplicate profile summary
    analysis["possible_duplicate_count"] = int(
        df["Possible_Duplicate_Profile"].sum()
    )

    return analysis


def display_analysis(analysis):
    """Display the generated analysis in a readable format."""

    print("\n" + "=" * 55)
    print("          EMPLOYEE DATA ANALYSIS REPORT")
    print("=" * 55)

    print("\nDATASET OVERVIEW")
    print("-" * 55)
    print("Total employees:", analysis["total_employees"])
    print("Total departments:", analysis["total_departments"])

    print("\nDEPARTMENT-WISE EMPLOYEE COUNT")
    print("-" * 55)
    print(analysis["department_counts"].to_string())

    print("\nAGE ANALYSIS")
    print("-" * 55)
    print(f"Average age: {analysis['average_age']:.2f}")
    print(f"Median age: {analysis['median_age']:.2f}")

   
    print("\nSALARY ANALYSIS")
    print("-" * 55)
    print(f"Average salary: Rs. {analysis['average_salary']:,.2f}")
    print(f"Median salary: Rs. {analysis['median_salary']:,.2f}")
    print(f"Minimum salary: Rs. {analysis['minimum_salary']:,.2f}")
    print(f"Maximum salary: Rs. {analysis['maximum_salary']:,.2f}")

    print("\nSALARY ANALYSIS WITHOUT OUTLIERS AND IMPUTED VALUES")
    print("-" * 55)
    print(
        f"Average salary: Rs. "
        f"{analysis['average_salary_without_outliers']:,.2f}"
    )
    print(
        f"Median salary: Rs. "
        f"{analysis['median_salary_without_outliers']:,.2f}"
    )
    print(
        "Records included:",
        analysis["salary_records_without_outliers"]
    )

    print("\nDEPARTMENT-WISE SALARY SUMMARY")
    print("-" * 55)
    print(analysis["department_salary"].to_string())

    print("\nDEPARTMENT-WISE SALARY SUMMARY WITHOUT OUTLIERS AND IMPUTED VALUES")
    print("-" * 55)
    print(
        analysis["department_salary_without_outliers"].to_string()
    )


    print("\nDATA QUALITY INDICATORS")
    print("-" * 55)
    print("Salary outliers flagged:",
          analysis["salary_outlier_count"])
    print("Possible duplicate profile rows flagged:",
          analysis["possible_duplicate_count"])

    print("\n" + "=" * 55)
    print("              ANALYSIS COMPLETED")
    print("=" * 55)
