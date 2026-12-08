import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# Read the Heart Disease dataset
heart = pd.read_csv("Heart_disease_cleveland_new.csv")

# Display the first five rows
print(heart.head())

# Display the dataset dimensions
print("Dataset shape:", heart.shape)

# Display column names
print("Columns:", heart.columns.tolist())

# Descriptive statistics
print("\nDescriptive statistics:")
print(heart.describe())

# Check missing values
print("\nMissing values:")
print(heart.isnull().sum())

# Count patients by target
print("\nHeart disease distribution:")
print(heart["target"].value_counts())

# Histograms of patient characteristics
fig, ax = plt.subplots(2, 2, figsize=(12, 8))

columns = ["age", "chol", "trestbps", "thalach"]
titles = [
    "Age Distribution",
    "Cholesterol Distribution",
    "Resting Blood Pressure Distribution",
    "Maximum Heart Rate Distribution"
]

for axis, column, title in zip(ax.flat, columns, titles):
    axis.hist(heart[column], bins=15, edgecolor="black")
    axis.set_title(title)
    axis.set_xlabel(column)
    axis.set_ylabel("Frequency")

plt.tight_layout()
plt.savefig("heart_distributions.png")
plt.show()

# Shapiro-Wilk normality test

for column in ["age", "chol", "trestbps", "thalach"]:
    statistic, p_value = stats.shapiro(heart[column])

    print(f"\nShapiro-Wilk test for {column}:")
    print(f"Statistic: {statistic:.4f}")
    print(f"P-value: {p_value:.6f}")

    if p_value < 0.05:
        print("Conclusion: Not normally distributed")
    else:
        print("Conclusion: Normality not rejected")

# Mann-Whitney U test: maximum heart rate comparison
group_0 = heart[heart["target"] == 0]["thalach"]
group_1 = heart[heart["target"] == 1]["thalach"]

statistic, p_value = stats.mannwhitneyu(
    group_0,
    group_1,
    alternative="two-sided"
)

print("\nMann-Whitney U test: Maximum Heart Rate vs Heart Disease")
print(f"U statistic: {statistic:.4f}")
print(f"P-value: {p_value:.6f}")

if p_value < 0.05:
    print("Conclusion: Significant difference between groups")
else:
    print("Conclusion: No statistically significant difference detected")

# Mean heart rate and uncertainty for both groups
mean_0 = group_0.mean()
mean_1 = group_1.mean()

sem_0 = stats.sem(group_0)
sem_1 = stats.sem(group_1)

print("\nMaximum heart rate comparison:")
print(f"No heart disease: {mean_0:.2f} +/- {sem_0:.2f}")
print(f"Heart disease: {mean_1:.2f} +/- {sem_1:.2f}")

# Plot means with error bars
plt.figure(figsize=(7, 5))

plt.errorbar(
    [0, 1],
    [mean_0, mean_1],
    yerr=[sem_0, sem_1],
    fmt="o",
    capsize=5
)

plt.xticks([0, 1], ["No heart disease", "Heart disease"])
plt.ylabel("Mean maximum heart rate (bpm)")
plt.title("Maximum Heart Rate Comparison")
plt.grid(True)

plt.tight_layout()
plt.savefig("heart_rate_comparison.png")
plt.show()

# Pearson correlation test
r, p_value = stats.pearsonr(heart["age"], heart["thalach"])

print("\nPearson correlation: Age vs Maximum Heart Rate")
print(f"Correlation coefficient: {r:.4f}")
print(f"P-value: {p_value:.6f}")

if p_value < 0.05:
    print("Conclusion: Significant linear correlation")
else:
    print("Conclusion: No statistically significant linear correlation detected")

# Age and maximum heart rate scatter plot
plt.figure(figsize=(7, 5))

plt.scatter(heart["age"], heart["thalach"], alpha=0.6)

plt.xlabel("Age (years)")
plt.ylabel("Maximum heart rate (bpm)")
plt.title("Age vs Maximum Heart Rate")
plt.grid(True)

plt.tight_layout()
plt.savefig("age_vs_heart_rate.png")
plt.show()

# Chemical dataset analysis
chemicals = pd.read_csv("chemicals_cancer(1).csv")

print("\nChemical dataset:")
print(chemicals.head())

print("\nDataset shape:", chemicals.shape)

print("\nColumns:", chemicals.columns.tolist())

print("\nMissing values:")
print(chemicals.isnull().sum())

# Correlation analysis for chemical dataset
print("\nChemical dataset correlations:")

for column in ["benzene", "cadmium", "pollution_index", "age"]:
    r, p = stats.pearsonr(chemicals[column], chemicals["malignancy"])

    print(f"\n{column} vs malignancy:")
    print(f"Correlation coefficient: {r:.4f}")
    print(f"P-value: {p:.6f}")

    if p < 0.05:
        print("Conclusion: Significant linear correlation")
    else:
        print("Conclusion: No significant linear correlation detected")

# Task 7: Check correlations after controlling for pollution

print("\nCorrelations within pollution index groups:")

low_pollution = chemicals[
    (chemicals["pollution_index"] > 40) &
    (chemicals["pollution_index"] < 60)
]

print("\nNumber of patients:", len(low_pollution))

for column in ["benzene", "cadmium"]:
    r, p = stats.pearsonr(
        low_pollution[column],
        low_pollution["malignancy"]
    )

    print(f"\n{column} vs malignancy:")
    print(f"Correlation coefficient: {r:.4f}")
    print(f"P-value: {p:.6f}")