import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# Create folder for charts
os.makedirs("charts", exist_ok=True)

df = pd.read_csv("data/cleaned_mental_health.csv")

# 1. Workplace Support vs Treatment
support_ct = pd.crosstab(df['benefits'], df['treatment'], normalize='index') * 100
support_ct.plot(kind='bar', stacked=True, colormap='coolwarm')
plt.title('Workplace Benefits vs Mental Health Treatment (%)')
plt.ylabel('Percentage')
plt.xlabel('Company offers benefits?')
plt.legend(title='Sought Treatment')
plt.tight_layout()
plt.savefig("charts/workplace_support.png")
plt.close()

# 2. Age, Gender & Treatment
sns.boxplot(x='Gender', y='Age', hue='treatment', data=df)
plt.title('Age & Gender Distribution by Mental Health Treatment')
plt.tight_layout()
plt.savefig("charts/age_gender_treatment.png")
plt.close()

# 3. Comfort discussing with coworkers/supervisors
coworker_support = pd.crosstab(df['coworkers'], df['supervisor'])
sns.heatmap(coworker_support, annot=True, fmt='d', cmap='Blues')
plt.title('Comfort Discussing Mental Health: Coworkers vs Supervisors')
plt.tight_layout()
plt.savefig("charts/comfort_discussion.png")
plt.close()

print("✅ Charts saved in the 'charts' folder!")
