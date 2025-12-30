import pandas as pd

views_series = pd.Series([120, 340, 560, 430, 290])
print(views_series)

data = {
    "time": ["09시", "12시", "15시", "18시", "21시"],
    "views": [120, 340, 560, 430, 290]
}

df = pd.DataFrame(data)

print(df)
print(df.dtypes)