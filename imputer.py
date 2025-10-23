import pandas as pd
def imputer(df,columns,method):
    for col in columns:
        if df[col].isnull().sum() == 0:
            continue
        if method=="mean":
            mean_value=df[col].mean()
            df[col].fillna(mean_value,inplace=True)
        elif method=="median":
            median_value=df[col].median()
            df[col].fillna(median_value,inplace=True)
        elif method=="mode":
            mode_value=df[col].mode()
            df[col].fillna(mode_value,inplace=True)
    return df


