"""
Basic usage example for legaldatasets

Run:
    python basic_usage.py
"""

import legaldatasets as ld

print("=== legaldatasets: Basic Usage Example ===\n")

# Load a dataset
print("Loading 'trump_lawsuits' dataset...")
trump_001 = ld.load_dataset("trump_lawsuits")

# Show basic information
print("\nFirst 5 rows:")
print(trump_001.head())

print("\nDataset shape:")
print(trump_001.shape)

print("\nColumn names:")
print(list(trump_001.columns))

# Load another dataset
print("\nLoading 'auto_insurance_claims' dataset...")
auto_insurance_001 = ld.load_dataset("auto_insurance_claims")

print("\nFirst 5 rows:")
print(auto_insurance_001.head())

# List all available datasets
print("Available datasets:")
print(ld.list_datasets())

# Describe a dataset
print("\nDataset description:")
print(ld.describe("auto_insurance_claims"))

print("\nDone.")