# ============================================
# Project: Prediction of Agriculture Crop Production in India
# Week 1: Dataset Exploration
# Author: Nithyasri Murugan
# ============================================

# Import Required Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("=" * 50)
print("Prediction of Agriculture Crop Production in India")
print("Week 1 - Dataset Exploration")
print("=" * 50)

# Load Dataset
# Replace the file name with your actual dataset name
df = pd.read_csv("crop_production.csv")

# Display First 5 Rows
print("\nFirst 5 Rows:")
print(df.head())

# Display Last 5 Rows
print("\nLast 5 Rows:")
print(df.tail())

# Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Column Names
print("\nColumn Names:")
print(df.columns)

# Dataset Information
print("\nDataset Information:")
df.info()

# Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Check Duplicate Rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Summary Statistics
print("\nSummary Statistics:")
print(df.describe())

# Display Data Types
print("\nData Types:")
print(df.dtypes)

# -------------------------------
# Basic Visualizations
# -------------------------------

# Plot top 10 crops (change column name if needed)
if "Crop" in df.columns:
    plt.figure(figsize=(10,5))
    df["Crop"].value_counts().head(10).plot(kind="bar")
    plt.title("Top 10 Crops")
    plt.xlabel("Crop")
    plt.ylabel("Count")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Plot Production Distribution (change column name if needed)
if "Production" in df.columns:
    plt.figure(figsize=(8,5))
    df["Production"].hist(bins=20)
    plt.title("Production Distribution")
    plt.xlabel("Production")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()

print("\nWeek 1 Dataset Exploration Completed Successfully!")
