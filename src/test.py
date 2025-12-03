# Testing the data

import pandas as pd

# Load
df = pd.read_csv('~/portfolio/projects/superconductor-ml/data/raw/train.csv')

# Quick check

print(f"Dataset shape: {df.shape}")
print(f"Target variable states: ")
print(df['critical_temp'].describe())
print(f"\nMissing values: {df.isnull().sum().sum()}")