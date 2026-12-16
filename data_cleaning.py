
"""
Data Cleaning Module
Thiranex - Data Cleaning and Visualization Project

Handles duplicate records, missing values, salary outliers,
data standardization, and possible duplicate employee profiles.
"""

import pandas as pd


def load_data(file_path):
    """Load the original employee dataset from an Excel file."""

    try:
        df = pd.read_excel(file_path)

        required_columns = [
            "Name", "Age", "Salary", "Join_Date", "Department"
        ]

        missing_columns = [
            column for column in required_columns
            if column not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Required columns are missing: {missing_columns}"
            )

        print("Dataset loaded successfully.")
        return df

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Dataset not found at: {file_path}"
        )


def clean_employee_data(df):
    """Clean employee data and generate quality indicators."""

    df = df.copy()

    original_rows = len(df)

    # 1. Standardize text columns
    for column in ["Name", "Department"]:
        df[column] = df[column].astype("string").str.strip()

    # 2. Convert columns to appropriate data types
    df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
    df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")
    df["Join_Date"] = pd.to_datetime(
        df["Join_Date"], errors="coerce"
    )

    # 3. Remove exact duplicate records
    duplicate_count = int(df.duplicated().sum())
    df = df.drop_duplicates().copy()

    # 4. Calculate missing values before imputation
    missing_before = df.isnull().sum().to_dict()

    # 5. Detect salary outliers using the IQR method
    observed_salary = df["Salary"].dropna()

    q1 = observed_salary.quantile(0.25)
    q3 = observed_salary.quantile(0.75)
    iqr = q3 - q1

    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    # Missing salaries are not classified as outliers
    df["Salary_Outlier"] = (
        (df["Salary"] < lower_limit) |
        (df["Salary"] > upper_limit)
    ).fillna(False).astype(bool)

    outlier_count = int(df["Salary_Outlier"].sum())

    # 6. Impute missing Age using department-wise median
    department_medians = df.groupby(
        "Department"
    )["Age"].transform("median")

    df["Age"] = df["Age"].fillna(department_medians)

    # Use overall median if a department has no available age values
    df["Age"] = df["Age"].fillna(df["Age"].median())

    # 7. Impute missing Salary using median of non-outlier salaries
    # Track salaries that need imputation
    df["Salary_Imputed"] = df["Salary"].isna()
    valid_salary = df.loc[
        (~df["Salary_Outlier"]) & df["Salary"].notna(),
        "Salary"
    ]

    salary_median = valid_salary.median()

    if pd.isna(salary_median):
        salary_median = df["Salary"].median()

    df["Salary"] = df["Salary"].fillna(salary_median)

    # 8. Identify possible duplicate employee profiles
    profile_columns = [
        "Name", "Age", "Join_Date", "Department"
    ]

    df["Possible_Duplicate_Profile"] = df.duplicated(
        subset=profile_columns,
        keep=False
    )

    # 9. Calculate missing values after cleaning
    missing_after = df.isnull().sum().to_dict()

    # 10. Prepare cleaning summary
    summary = {
        "original_rows": original_rows,
        "duplicate_rows_removed": duplicate_count,
        "final_rows": len(df),
        "missing_values_before": missing_before,
        "missing_values_after": missing_after,
        "salary_lower_limit": lower_limit,
        "salary_upper_limit": upper_limit,
        "salary_outliers": outlier_count,
        "possible_duplicate_profiles": int(
            df["Possible_Duplicate_Profile"].sum()
        )
    }

    print("Data cleaning completed successfully.")

    return df, summary


def save_cleaned_data(df, output_path):
    """Save the cleaned dataset as an Excel file."""

    df.to_excel(output_path, index=False)

    print(f"Cleaned dataset saved to: {output_path}")
