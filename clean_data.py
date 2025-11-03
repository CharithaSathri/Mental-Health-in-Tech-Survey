import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data/survey.csv")

print("Original shape:", df.shape)

# 1. --- Clean Age ---
if 'Age' in df.columns:
    df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
    df = df[(df['Age'] >= 18) & (df['Age'] <= 65)]  # keep realistic ages
else:
    print("⚠️ No 'Age' column found in dataset")

# 2. --- Clean Gender ---
def clean_gender(g):
    if pd.isna(g):
        return np.nan
    g = str(g).strip().lower()
    if 'female' in g or g in ['f', 'woman', 'female']:
        return 'female'
    elif 'male' in g or g in ['m', 'man', 'male']:
        return 'male'
    else:
        return 'other'

if 'Gender' in df.columns:
    df['Gender'] = df['Gender'].apply(clean_gender)
else:
    print("⚠️ No 'Gender' column found in dataset")

# 3. --- Handle Missing Values ---
# Drop rows missing crucial information
important_cols = ['Gender', 'Age', 'treatment']
for col in important_cols:
    if col in df.columns:
        df = df[df[col].notna()]

# Optional: fill missing values for others with 'Unknown'
df = df.fillna('Unknown')

# 4. --- Save cleaned dataset ---
df.to_csv("data/cleaned_mental_health.csv", index=False)
print("✅ Cleaned data saved as data/cleaned_mental_health.csv")
print("New shape:", df.shape)

# 5. --- Quick check ---
print("\nGender distribution:\n", df['Gender'].value_counts())
print("\nAge summary:\n", df['Age'].describe())
