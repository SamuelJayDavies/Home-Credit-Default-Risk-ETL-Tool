from src.extract import (
    csv_to_dataframe,
    profile_dataframe,
    profile_financial_data,
    generate_baseline
)


def main():

    # Extract source data
    previous_application_df = csv_to_dataframe(
        "data/raw/previous_application.csv"
    )

    # Profile source data
    profile_dataframe(previous_application_df)

    # Profile financial information
    profile_financial_data(previous_application_df)

    # Establish reconciliation baseline
    baseline = generate_baseline(previous_application_df)

    print("\n===== RECONCILIATION BASELINE =====")

    for metric, value in baseline.items():
        print(f"{metric}: {value:,}")


if __name__ == "__main__":
    main()