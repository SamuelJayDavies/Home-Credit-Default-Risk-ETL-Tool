import pandas as pd

def csv_to_dataframe(csv_file_path: str) -> pd.DataFrame:
    
    return pd.read_csv(csv_file_path)


application_train_df = csv_to_dataframe("data/raw/application_train.csv")

#print(application_train_df.head(10))
#print(application_train_df.describe())

print(application_train_df.shape)
#print(application_train_df.dtypes)

# Calculate the number of missing values per column
application_null_train_df = application_train_df.isnull().sum()

print(f"Percentage of missing values per column: \n{(application_train_df.isnull().mean() * 100).sort_values(ascending=False)}")

# Rate_interest_privileged = 99.6%
# Rate_interest_primary = 99.6%
# Amt_down_payment = 53.6%
# Rate_down_payment = 53.6%
# Name_type_suite = 49.1%

print(f"Number of duplicate values per column: \n{application_train_df.apply(lambda col: col.duplicated().sum())}")

print(f"SK_ID_CURR duplicate count: \n{application_train_df["SK_ID_CURR"].duplicated().sum()}")
print(f"SK_ID_CURR missing count: \n{application_train_df.SK_ID_CURR.isnull().sum()}")


# Exploratory Analysis
print(f"Total Value of AMT_CREDIT: \n{application_train_df["AMT_CREDIT"].sum()}")
print(application_train_df["AMT_CREDIT"].describe())
print(application_train_df[application_train_df["AMT_CREDIT"] <= 0])
print(application_train_df["NAME_CONTRACT_TYPE"].unique().value_counts())

print(f"Total Credit Amount grouped by loan contract type: \n{application_train_df.groupby("NAME_CONTRACT_TYPE")["AMT_CREDIT"].sum()}")