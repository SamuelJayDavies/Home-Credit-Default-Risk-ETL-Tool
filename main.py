import pandas as pd

from src.extract import (
    csv_to_dataframe,
    profile_dataframe,
    profile_financial_data,
    generate_baseline,
)

from src.transform import (
    transform_previous_applications,
    KEPT_FEATURES,
    schema_conversion,
    standardise_values,
    verify_transformation
)

DF_PATH = "data/raw/previous_application.csv"


def main():
    
    # EXTRACT --

    # Extract source data
    previous_application_df = csv_to_dataframe(DF_PATH)

    # Profile source data
    #profile_dataframe(previous_application_df)

    # Profile financial information
    #profile_financial_data(previous_application_df)

    # Establish reconciliation baseline
    #baseline = generate_baseline(previous_application_df)

    #print("\n===== RECONCILIATION BASELINE =====")

    #for metric, value in baseline.items():
    #    print(f"{metric}: {value:,}")
        
    # TRANSFORM --
    
    transformed_df = schema_conversion(previous_application_df)
    
    standardised_df = standardise_values(transformed_df)
    
    if verify_transformation(previous_application_df, standardised_df):
        standardised_df.to_csv("data/processed/standardised_previous_application.csv", index=False)
        
        

if __name__ == "__main__":
    main()