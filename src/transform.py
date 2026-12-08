import pandas as pd

from src.extract import csv_to_dataframe

KEPT_FEATURES = ["loan_id", "customer_id", "contract_type", "requested_amount", "credit_amount", "annuity_amount", "down_payment", "contract_status"]

def transform_previous_applications(previous_df: pd.DataFrame) -> pd.DataFrame:
    
    return previous_df.rename(columns={'SK_ID_PREV': 'loan_id', 'SK_ID_CURR': 'customer_id',
                                'NAME_CONTRACT_TYPE': 'contract_type', 'AMT_APPLICATION': 'requested_amount',
                                'AMT_CREDIT': 'credit_amount', 'AMT_ANNUITY': 'annuity_amount',
                                'AMT_DOWN_PAYMENT': 'down_payment', 'NAME_CONTRACT_STATUS': 'contract_status',
                                'CNT_PAYMENT': 'payment_count'})


