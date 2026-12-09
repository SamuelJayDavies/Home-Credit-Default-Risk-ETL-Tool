import pandas as pd

from src.extract import csv_to_dataframe, generate_baseline

KEPT_FEATURES = ["loan_id", "customer_id", "contract_type", "requested_amount", "credit_amount", "annuity_amount", "down_payment", "contract_status", "payment_count"]

def transform_previous_applications(previous_df: pd.DataFrame) -> pd.DataFrame:
    
    return previous_df.rename(columns={'SK_ID_PREV': 'loan_id', 'SK_ID_CURR': 'customer_id',
                                'NAME_CONTRACT_TYPE': 'contract_type', 'AMT_APPLICATION': 'requested_amount',
                                'AMT_CREDIT': 'credit_amount', 'AMT_ANNUITY': 'annuity_amount',
                                'AMT_DOWN_PAYMENT': 'down_payment', 'NAME_CONTRACT_STATUS': 'contract_status',
                                'CNT_PAYMENT': 'payment_count'})


def schema_conversion(df: pd.DataFrame) -> pd.DataFrame:
    
    transformed_df = transform_previous_applications(df)
    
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

def verify_transformation(original_df: pd.DataFrame, standardised_df: pd.DataFrame) -> bool:
    
    original_baseline = generate_baseline(original_df)
    standardised_baseline = generate_baseline(standardised_df, isStandardised=True)
    
    if original_baseline == standardised_baseline:
        return True
    else:
        
        print(original_baseline)
        
        print(standardised_baseline)
        
        return False 