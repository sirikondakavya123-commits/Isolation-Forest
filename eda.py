import pandas as pd

df = pd.read_csv("data/creditcard.csv")

print("Shape:", df.shape)

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicates")
print(df.duplicated().sum())

df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

df.to_csv(
    "data/cleaned_creditcard.csv",
    index=False
)

print("Cleaned dataset saved")