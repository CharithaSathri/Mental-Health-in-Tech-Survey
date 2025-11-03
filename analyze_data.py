import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("data/cleaned_mental_health.csv")

print("✅ Data loaded successfully!")
print(df.head())

# 1. --- Workplace support impact ---
if 'treatment' in df.columns and 'benefits' in df.columns:
    support_ct = pd.crosstab(df['benefits'], df['treatment'], normalize='index') * 100
    print("\n💼 Impact of workplace benefits on mental health treatment:\n", support_ct)

    # Visualization
    support_ct.plot(kind='bar', stacked=True)
    plt.title('Workplace Benefits vs Mental Health Treatment (%)')
    plt.ylabel('Percentage')
    plt.xlabel('Company offers benefits?')
    plt.legend(title='Sought Treatment')
    plt.tight_layout()
    plt.show()

# 2. --- Correlation between Age, Gender, and Seeking Help ---
if 'Gender' in df.columns and 'treatment' in df.columns:
    sns.boxplot(x='Gender', y='Age', hue='treatment', data=df)
    plt.title('Age, Gender, and Mental Health Treatment')
    plt.tight_layout()
    plt.show()

# 3. --- Attitude toward discussing mental health ---
if 'coworkers' in df.columns and 'supervisor' in df.columns:
    coworker_support = pd.crosstab(df['coworkers'], df['supervisor'])
    sns.heatmap(coworker_support, annot=True, fmt='d', cmap='coolwarm')
    plt.title('Comfort Discussing Mental Health: Coworkers vs Supervisors')
    plt.tight_layout()
    plt.show()

# 4. --- General Summary ---
print("\n🧠 Key Observations:")
print(f"- Dataset contains {len(df)} responses.")
print("- Shows how company support and attitudes shape mental health outcomes.")
