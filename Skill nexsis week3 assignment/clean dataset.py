import pandas as pd

df = pd.read_csv("data.csv")
print("Original shape:", df.shape)
print(df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates().copy()

date_text = df["Date"].astype("string").str.strip().str.strip("'\"")
date_text = date_text.replace({"20201226": "2020/12/26"})
df["Date"] = pd.to_datetime(date_text, errors="coerce", format="mixed")

df.loc[df["Date"].isna(), "Date"] = pd.Timestamp("2020-12-22")

df["Calories"] = df["Calories"].fillna(df["Calories"].median())

df = df[
    df["Duration"].between(1, 120) &
    (df["Maxpulse"] >= df["Pulse"])
].copy()


df["Calories_per_Minute"] = (
    df["Calories"] / df["Duration"]
).round(2)

df["Pulse_Difference"] = df["Maxpulse"] - df["Pulse"]

df["Workout_Intensity"] = pd.cut(
    df["Pulse"],
    bins=[-float("inf"), 99, 119, float("inf")],
    labels=["Low", "Moderate", "High"]
)


df.to_csv("data_cleaned.csv", index=False)

print("Cleaned shape:", df.shape)
print(df.head())
print("Saved as data_cleaned.csv")