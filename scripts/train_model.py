import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
df = pd.read_csv("data/medical_device_validation.csv")

# Features (remove id and target)
X = df.drop(["device_id", "failure_status"], axis=1)

# Target
y = df["failure_status"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = RandomForestClassifier(random_state=42)

# Train model
model.fit(X_train, y_train)

# Predictions
pred = model.predict(X_test)

# Results
print("Accuracy:", accuracy_score(y_test, pred))

print("\nClassification Report:\n")
print(classification_report(y_test, pred))

import joblib

joblib.dump(model, "device_failure_model.pkl")

print("Model saved successfully")