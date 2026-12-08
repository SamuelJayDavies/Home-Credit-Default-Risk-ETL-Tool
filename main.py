import pandas as pd

from src.extract import (
    csv_to_dataframe,
    profile_dataframe,
    profile_financial_data,
    generate_baseline,
)

from src.transform import (
    transform_previous_applications,
    KEPT_FEATURES
)

DF_PATH = "data/raw/previous_application.csv"


def main():

    # Extract source data
    previous_application_df = csv_to_dataframe(DF_PATH)

    # Profile source data
    profile_dataframe(previous_application_df)

    # Profile financial information
    profile_financial_data(previous_application_df)

    # Establish reconciliation baseline
    baseline = generate_baseline(previous_application_df)

    print("\n===== RECONCILIATION BASELINE =====")

    for metric, value in baseline.items():
        print(f"{metric}: {value:,}")
        
def schema_conversion():
    
    # Renaming features to match desired database schema
    previous_application_df = csv_to_dataframe(DF_PATH)
    
    transformed_df = transform_previous_applications(previous_application_df)
    
    return transformed_df[KEPT_FEATURES]

def _payment_count_consolidation(payment_counts: pd.Series) -> pd.Series:
    
    # Identify non-missing fractional values
    invalid_mask = (
        payment_counts.notna() &
        (payment_counts % 1 != 0)
    )

    # Raise an error if invalid values exist
    if invalid_mask.any():
        raise ValueError(
            f"Found {invalid_mask.sum()} invalid payment counts."
        )

    # Convert to nullable integer
    return payment_counts.astype("Int64")
        
    
    
def standardise_values(df: pd.DataFrame) -> pd.DataFrame:
    
    # print(df["contract_type"].unique())
    
    standardised_categories = ['contract_type', 'contract_status']
    
    for column in standardised_categories:
        
        df[column] = df[column].str.strip().str.lower().str.replace(r'\s+', "_", regex=True)
    
    
    df['payment_count'] = _payment_count_consolidation(df["payment_count"])
    
    return df
    


if __name__ == "__main__":
    #main()
    transformed_df = schema_conversion()
    
    print(transformed_df)
    
    standardised_df = standardise_values(transformed_df)
    
    print(standardised_df[["contract_type", "contract_status"]])