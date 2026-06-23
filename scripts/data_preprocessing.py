import pandas as pd
import numpy as np

df = pd.read_csv("data/ai4i2020.csv")

medical_df = pd.DataFrame()

medical_df["device_id"] = ["MD-" + str(i) for i in range(len(df))]
medical_df["temperature"] = df["Air temperature [K]"]
medical_df["pressure"] = df["Torque [Nm]"] * 2.5
medical_df["battery_voltage"] = np.random.uniform(3.2,4.2,len(df))
medical_df["sensor_accuracy"] = 100 - (df["Tool wear [min]"]/10)
medical_df["humidity"] = np.random.uniform(35,70,len(df))
medical_df["test_duration"] = df["Tool wear [min]"]
medical_df["vibration_level"] = df["Rotational speed [rpm]"]/1000
medical_df["power_consumption"] = (
    df["Torque [Nm]"] * df["Rotational speed [rpm]"]
)/1000
medical_df["failure_status"] = df["Machine failure"]

medical_df.to_csv("data/medical_device_validation.csv",index=False)

print(medical_df.head())