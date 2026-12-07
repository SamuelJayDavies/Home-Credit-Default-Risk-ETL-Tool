import pandas as pd

def csv_to_dataframe(csv_file_path: str) -> pd.DataFrame:
    
    return pd.read_csv(csv_file_path)


application_train_df = csv_to_dataframe("data/raw/previous_application.csv")

#print(application_train_df.head(10))
#print(application_train_df.describe())

#print(application_train_df.shape)
#print(application_train_df.dtypes)

# Calculate the number of missing values per column
print(application_train_df.isnull().sum())

