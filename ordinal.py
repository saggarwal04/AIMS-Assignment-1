import pandas as pd
def ordinalencoder(df,columns):
    for col in columns:
        values = df[col].unique()
        col_values=df[col].tolist()
        df.drop(col, axis=1, inplace=True)
        for i in range(len(col_values)):
            for j in range(len(values)):
                if col_values[i]==values[j]:
                    col_values[i]=j
        df[col]=col_values
    return df
