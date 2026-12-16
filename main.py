
"""
Main Execution File
Thiranex - Data Cleaning and Visualization Project

Coordinates data loading, cleaning, analysis,
visualization, and output generation.
"""

from pathlib import Path

from data_cleaning import (
    load_data,
    clean_employee_data,
    save_cleaned_data
)

from analysis import (
    generate_analysis,
    display_analysis
)

from visualization import create_visualizations


# Define project directories
BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "data" / "sample_data_cleaning_project.xlsx"
OUTPUT_DIR = BASE_DIR / "outputs"



def save_project_summary(cleaning_summary, analysis):
    """Save important project findings to a text report."""

    report_path = OUTPUT_DIR / "project_summary.txt"

    with open(report_path, "w", encoding="utf-8") as file:

        file.write("THIRANEX - DATA CLEANING AND VISUALIZATION\n")
        file.write("=" * 60 + "\n\n")

        # 1. Data cleaning summary
        file.write("DATA CLEANING SUMMARY\n")
        file.write("-" * 60 + "\n")

        for key, value in cleaning_summary.items():
            file.write(f"{key}: {value}\n")

        # 2. Overall employee analysis
        file.write("\nEMPLOYEE ANALYSIS\n")
        file.write("-" * 60 + "\n")

        file.write(
            f"Total employees: {analysis['total_employees']}\n"
        )
        file.write(
            f"Total departments: {analysis['total_departments']}\n"
        )
        file.write(
            f"Average age: {analysis['average_age']:.2f}\n"
        )
        file.write(
            f"Average salary: Rs. {analysis['average_salary']:,.2f}\n"
        )
        file.write(
            f"Median salary: Rs. {analysis['median_salary']:,.2f}\n"
        )

        # 3. Salary analysis without outliers and imputed values
        file.write("\nSALARY ANALYSIS WITHOUT OUTLIERS AND IMPUTED VALUES\n")
        file.write("-" * 60 + "\n")

        file.write(
            f"Average salary: Rs. "
            f"{analysis['average_salary_without_outliers']:,.2f}\n"
        )
        file.write(
            f"Median salary: Rs. "
            f"{analysis['median_salary_without_outliers']:,.2f}\n"
        )
        file.write(
            f"Records included: "
            f"{analysis['salary_records_without_outliers']}\n"
        )

        # 4. Department-wise salary analysis
        file.write("\nDEPARTMENT-WISE SALARY ANALYSIS\n")
        file.write("-" * 60 + "\n")
        file.write(analysis["department_salary"].to_string())

        # 5. Department-wise analysis without outliers and imputed values
        file.write(
            "\n\nDEPARTMENT-WISE SALARY ANALYSIS "
            "WITHOUT OUTLIERS AND IMPUTED VALUES\n"
        )
        file.write("-" * 60 + "\n")
        file.write(
            analysis["department_salary_without_outliers"].to_string()
        )

        # 6. Data quality observations
        file.write("\n\nDATA QUALITY OBSERVATIONS\n")
        file.write("-" * 60 + "\n")
        file.write(
            f"Salary outliers flagged: "
            f"{analysis['salary_outlier_count']}\n"
        )
        file.write(
            f"Possible duplicate profile rows flagged: "
            f"{analysis['possible_duplicate_count']}\n"
        )

        file.write(
            "\nNote: Salary outliers are statistical flags and "
            "are not automatically errors. Possible duplicate "
            "profiles require manual verification.\n"
        )

        file.write("\nPROJECT COMPLETED SUCCESSFULLY.\n")

    print(f"Project summary saved to: {report_path}")


def main():

    print("\n" + "=" * 60)
    print("THIRANEX - DATA CLEANING AND VISUALIZATION PROJECT")
    print("=" * 60)

    # Create output directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Step 1: Load original dataset
    print("\nSTEP 1: LOADING DATA")
    df = load_data(DATA_PATH)

    print("Original dataset shape:", df.shape)

    # Step 2: Clean the dataset
    print("\nSTEP 2: DATA CLEANING")
    cleaned_df, cleaning_summary = clean_employee_data(df)

    print("Cleaned dataset shape:", cleaned_df.shape)

    # Step 3: Save cleaned dataset
    print("\nSTEP 3: SAVING CLEANED DATA")
    cleaned_file = OUTPUT_DIR / "final_cleaned_employee_data.xlsx"

    save_cleaned_data(cleaned_df, cleaned_file)

    # Step 4: Generate statistical analysis
    print("\nSTEP 4: DATA ANALYSIS")
    analysis = generate_analysis(cleaned_df)

    display_analysis(analysis)

    # Save department-wise analysis
    department_file = OUTPUT_DIR / "department_salary_analysis.csv"

    analysis["department_salary"].to_csv(department_file)

    print(f"Department analysis saved to: {department_file}")

    # Step 5: Generate visualizations
    print("\nSTEP 5: GENERATING VISUALIZATIONS")

    create_visualizations(cleaned_df, OUTPUT_DIR / "charts")

    # Step 6: Save project summary
    print("\nSTEP 6: SAVING PROJECT SUMMARY")

    save_project_summary(cleaning_summary, analysis)

    print("\n" + "=" * 60)
    print("PROJECT EXECUTION COMPLETED SUCCESSFULLY!")
    print("=" * 60)

    print("\nCheck the outputs folder for:")
    print("1. Cleaned employee Excel file")
    print("2. Department salary analysis CSV")
    print("3. Project summary report")
    print("4. Five visualization charts")


if __name__ == "__main__":
    main()
