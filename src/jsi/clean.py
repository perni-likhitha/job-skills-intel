
import pandas as pd


def clean_postings(df):

    # Create a copy of original dataset
    df_clean = df.copy()

    # Clean text columns
    text_columns = df_clean.select_dtypes(
        include=["object", "str"]
    ).columns

    for col in text_columns:
        df_clean[col] = df_clean[col].str.strip()

    # Convert empty strings to missing values
    df_clean = df_clean.replace(
        r"^\s*$", pd.NA, regex=True
    )

    # Remove rows with missing essential information
    df_clean = df_clean.dropna(
        subset=["job_id", "title", "description"]
    )

    # Remove duplicate job IDs
    df_clean = df_clean.drop_duplicates(
        subset=["job_id"]
    )

    return df_clean
