import pandas as pd
from sklearn.ensemble import IsolationForest

# Load dataset
df = pd.read_csv("data/medical_device_validation.csv")

# Remove target and id
X = df.drop(["device_id", "failure_status"], axis=1)

# Create model
model = IsolationForest(random_state=42)

# Predict anomalies
df["anomaly"] = model.fit_predict(X)

# Show counts
print("Anomaly Counts:")
print(df["anomaly"].value_counts())

# Show abnormal devices
anomalies = df[df["anomaly"] == -1]

print("\nAbnormal Devices:")
print(anomalies.head())