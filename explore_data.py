import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv("data/survey.csv")

# 2. See basic info
print("Rows and Columns:", df.shape)
print("\nColumn Names:\n", df.columns.tolist())

# 3. Display first few rows
print("\nPreview of dataset:\n", df.head())

# 4. Data types and missing values
print("\nDataset Info:\n")
print(df.info())

# 5. Check for missing values
print("\nMissing values per column:\n")
print(df.isnull().sum().sort_values(ascending=False).head(10))

# 6. Quick value checks
if 'Gender' in df.columns:
    print("\nGender values:\n", df['Gender'].value_counts().head(10))
if 'treatment' in df.columns:
    print("\nTreatment values:\n", df['treatment'].value_counts())

# 7. Optional: simple charts
sns.histplot(df['Age'], bins=20, kde=True)
plt.title("Age Distribution")
plt.show()

sns.countplot(x='Gender', data=df)
plt.title("Gender Distribution")
plt.show()

sns.countplot(x='treatment', data=df)
plt.title("People Who Have Sought Treatment")
plt.show()
