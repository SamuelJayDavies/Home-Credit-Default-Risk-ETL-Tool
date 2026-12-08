import pandas as pd

def csv_to_dataframe(csv_file_path: str) -> pd.DataFrame:
    
    return pd.read_csv(csv_file_path)

def profile_dataframe(df: pd.DataFrame) -> None:
    """Generate a data quality profile for the source dataset."""

    # Dataset overview
    print("\n===== DATASET OVERVIEW =====")
    print(f"Total rows: {df.shape[0]:,}")
    print(f"Total columns: {df.shape[1]}")
    print(f"\nColumn data types:\n{df.dtypes}")

    # Missing values
    print("\n===== MISSING VALUES =====")

    missing_values = pd.DataFrame({"Missing Count": df.isna().sum(), "Missing Percentage": df.isna().mean() * 100})

    print(missing_values.sort_values(by="Missing Percentage", ascending=False).round(2))

    # Duplicate records
    print("\n===== DUPLICATE RECORDS =====")
    print(f"Duplicate rows: {df.duplicated().sum():,}")

    # Primary key validation
    print("\n===== PRIMARY KEY VALIDATION =====")
    print(f"Duplicate loan IDs: {df['SK_ID_PREV'].duplicated().sum():,}")
    print(f"Missing loan IDs: {df['SK_ID_PREV'].isna().sum():,}")

    # Customer identifier profiling
    print("\n===== CUSTOMER IDENTIFIERS =====")
    print(f"Unique customers: {df['SK_ID_CURR'].nunique():,}")
    print(f"Repeated customer IDs: {df['SK_ID_CURR'].duplicated().sum():,}")
    print(f"Missing customer IDs: {df['SK_ID_CURR'].isna().sum():,}")


def profile_financial_data(df: pd.DataFrame) -> None:
    """Analyse financial values and potential data quality issues."""

    # Credit amount analysis
    print("\n===== CREDIT AMOUNT ANALYSIS =====")

    print(f"Total credit amount: {df['AMT_CREDIT'].sum():,.2f}")
    print(f"Missing credit amounts: {df['AMT_CREDIT'].isna().sum():,}")
    print(f"\nCredit statistics:\n{df['AMT_CREDIT'].describe()}")

    # Investigate potentially invalid credit amounts
    print("\n===== NON-POSITIVE CREDIT AMOUNTS =====")

    zero_credit = df[df["AMT_CREDIT"] == 0]
    negative_credit = df[df["AMT_CREDIT"] < 0]

    print(f"Zero credit amounts: {len(zero_credit):,}")
    print(f"Negative credit amounts: {len(negative_credit):,}")

    print("\nZero credit amounts by contract status:")
    print(zero_credit["NAME_CONTRACT_STATUS"].value_counts())

    print("\nNegative credit amounts by contract status:")
    print(negative_credit["NAME_CONTRACT_STATUS"].value_counts())

    # Loan contract types
    print("\n===== CONTRACT TYPES =====")
    print(df["NAME_CONTRACT_TYPE"].value_counts(dropna=False))

    # Grouped financial analysis
    print("\n===== CREDIT BY CONTRACT TYPE =====")

    credit_summary = df.groupby("NAME_CONTRACT_TYPE", dropna=False)["AMT_CREDIT"].agg(["count", "sum", "mean", "min", "max"])
    
    # Really useful for getting numbers to be read more easibly
    with pd.option_context("display.float_format", "{:,.2f}".format):
        print(credit_summary)


def generate_baseline(df: pd.DataFrame) -> dict:
    """Record source metrics for post-migration reconciliation."""

    return {
        "total_records": len(df),
        "unique_loans": df["SK_ID_PREV"].nunique(),
        "unique_customers": df["SK_ID_CURR"].nunique(),
        "total_credit": df["AMT_CREDIT"].sum(),
        "total_requested": df["AMT_APPLICATION"].sum(),
        "total_annuity": df["AMT_ANNUITY"].sum(),
        "total_down_payment": df["AMT_DOWN_PAYMENT"].sum(),
        "missing_credit_amounts": df["AMT_CREDIT"].isna().sum()
    }