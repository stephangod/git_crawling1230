import pandas as pd

df = pd.read_csv("issue_data.csv")

# print(df.head())
# print(df.info())

# views = df["views"]
# print(views)


print(df.iloc[0])
# print(df.loc[0, "media"])