import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/medical_device_validation.csv")

# ---------------------------
# Chart 1: Failure Distribution
# ---------------------------
df["failure_status"].value_counts().plot(kind="bar")

plt.title("Device Failure Distribution")
plt.xlabel("Failure Status (0 = Pass, 1 = Fail)")
plt.ylabel("Count")

plt.show()

# ---------------------------
# Chart 2: Temperature Distribution
# ---------------------------
df["temperature"].hist(bins=30)

plt.title("Temperature Distribution")
plt.xlabel("Temperature")
plt.ylabel("Count")

plt.show()

# ---------------------------
# Chart 3: Battery Voltage Distribution
# ---------------------------
df["battery_voltage"].hist(bins=30)

plt.title("Battery Voltage Distribution")
plt.xlabel("Battery Voltage")
plt.ylabel("Count")

plt.show()