
"""
Data Visualization Module
Thiranex - Data Cleaning and Visualization Project

Creates professional charts to understand employee
distribution, age, salary, and department-level patterns.
"""

import os
import matplotlib.pyplot as plt
import seaborn as sns


def create_visualizations(df, output_dir):
    """Generate and save all employee data visualizations."""

    os.makedirs(output_dir, exist_ok=True)

    # Consistent visual style
    sns.set_theme(style="whitegrid", context="notebook")

    # 1. Department-wise employee distribution
    plt.figure(figsize=(9, 6))
    sns.countplot(
        data=df,
        x="Department",
        order=sorted(df["Department"].dropna().unique())
    )
    plt.title("Employee Distribution by Department",
              fontsize=15, fontweight="bold")
    plt.xlabel("Department")
    plt.ylabel("Number of Employees")
    plt.tight_layout()
    plt.savefig(
        os.path.join(output_dir, "department_distribution.png"),
        dpi=300, bbox_inches="tight"
    )
    plt.close()

    # 2. Age distribution
    plt.figure(figsize=(9, 6))
    sns.histplot(
        data=df,
        x="Age",
        bins=10,
        kde=True
    )
    plt.title("Employee Age Distribution",
              fontsize=15, fontweight="bold")
    plt.xlabel("Age")
    plt.ylabel("Number of Employees")
    plt.tight_layout()
    plt.savefig(
        os.path.join(output_dir, "age_distribution.png"),
        dpi=300, bbox_inches="tight"
    )
    plt.close()

    # 3. Salary distribution
    plt.figure(figsize=(9, 6))
    sns.histplot(
        data=df,
        x="Salary",
        bins=10,
        kde=True
    )
    plt.title("Employee Salary Distribution",
              fontsize=15, fontweight="bold")
    plt.xlabel("Salary")
    plt.ylabel("Number of Employees")
    plt.ticklabel_format(style="plain", axis="x")
    plt.tight_layout()
    plt.savefig(
        os.path.join(output_dir, "salary_distribution.png"),
        dpi=300, bbox_inches="tight"
    )
    plt.close()

    # 4. Department-wise salary comparison
    plt.figure(figsize=(9, 6))
    sns.boxplot(
        data=df,
        x="Department",
        y="Salary",
        order=sorted(df["Department"].dropna().unique())
    )
    plt.title("Salary Comparison Across Departments",
              fontsize=15, fontweight="bold")
    plt.xlabel("Department")
    plt.ylabel("Salary")
    plt.ticklabel_format(style="plain", axis="y")
    plt.tight_layout()
    plt.savefig(
        os.path.join(output_dir, "department_salary_comparison.png"),
        dpi=300, bbox_inches="tight"
    )
    plt.close()

    # 5. Salary distribution excluding flagged outliers
    regular_salary = df.loc[
        ~df["Salary_Outlier"],
        "Salary"
    ]

    plt.figure(figsize=(9, 6))
    sns.histplot(
        regular_salary,
        bins=10,
        kde=True
    )
    plt.title("Salary Distribution Without Flagged Outliers",
              fontsize=15, fontweight="bold")
    plt.xlabel("Salary")
    plt.ylabel("Number of Employees")
    plt.ticklabel_format(style="plain", axis="x")
    plt.tight_layout()
    plt.savefig(
        os.path.join(output_dir, "salary_without_outliers.png"),
        dpi=300, bbox_inches="tight"
    )
    plt.close()

    print(f"All visualizations saved in: {output_dir}")
