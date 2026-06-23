import pandas as pd

# Load processed dataset
df = pd.read_csv("data/medical_device_validation.csv")

print("========== SHAPE ==========")
print(df.shape)

print("\n========== NULL VALUES ==========")
print(df.isnull().sum())

print("\n========== FIRST 5 ROWS ==========")
print(df.head())

print("\n========== SUMMARY ==========")
print(df.describe())

print("\n========== FAILURE DISTRIBUTION ==========")
print(df["failure_status"].value_counts())