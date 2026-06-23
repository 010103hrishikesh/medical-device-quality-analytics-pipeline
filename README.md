# Medical Device Quality Analytics Pipeline

An end-to-end data analytics and machine learning pipeline designed to monitor medical device validation testing, predict device failures, detect abnormal device behavior, and provide real-time quality monitoring through SQL integration and interactive Power BI dashboards.

## Project Overview

This project simulates real-world medical device validation testing data to analyze product performance, identify potential failures, and improve quality assurance workflows during testing and manufacturing stages.

The dataset includes the following validation parameters:

* Device ID (`device_id`)
* Temperature (`temperature`)
* Pressure (`pressure`)
* Battery Voltage (`battery_voltage`)
* Sensor Accuracy (`sensor_accuracy`)
* Humidity (`humidity`)
* Test Duration (`test_duration`)
* Vibration Level (`vibration_level`)
* Power Consumption (`power_consumption`)
* Failure Status (`failure_status`)

## Key Features

* Built automated data preprocessing and transformation pipeline for device testing data
* Performed Exploratory Data Analysis (EDA) to identify testing patterns and anomalies
* Developed a Random Forest machine learning model for device failure prediction
* Implemented Isolation Forest anomaly detection to detect abnormal device behavior
* Integrated SQLite database for structured data storage and SQL-based analytics
* Designed interactive Power BI dashboard for monitoring device quality metrics and validation performance

## Technology Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* SQL (SQLite)
* Power BI
* Machine Learning
* Data Analytics
* Git & GitHub

## Project Workflow

Dataset Collection
→ Data Preprocessing & Cleaning
→ Exploratory Data Analysis
→ SQL Database Storage
→ Machine Learning Model Training
→ Anomaly Detection
→ Power BI Dashboard Visualization

## Business Outcome

The pipeline helps simulate a real-world medical device quality assurance workflow by enabling:

* Early device failure prediction
* Detection of abnormal device behavior during testing
* Continuous monitoring of device performance metrics
* Data-driven decision making for product validation and quality assurance
