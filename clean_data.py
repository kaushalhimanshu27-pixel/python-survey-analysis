import pandas as pd

# Load the raw survey data (semicolon-separated)
df = pd.read_csv("student-mat.csv", sep=";")

# Make a working copy so the original stays unchanged
df_clean = df.copy()

# Drop rows with missing final grades (G3), if any
df_clean = df_clean.dropna(subset=["G3"])

# Remove duplicate rows
print("Duplicates found:", df_clean.duplicated().sum())
df_clean = df_clean.drop_duplicates()

# Confirm the final size
print(df_clean.shape)

# Save the cleaned copy, leaving the original file untouched
df_clean.to_csv("student-mat-clean.csv", index=False, sep=";")