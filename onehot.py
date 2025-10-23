import pandas as pd
def onehotencoder(df,columns):
    for col in columns:
        values = df[col].unique()
        for val in values:
            df[f"{col}_{val}"] = (df[col] == val).astype(int)
        df.drop(col, axis=1, inplace=True)
    return df
