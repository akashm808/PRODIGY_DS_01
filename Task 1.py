import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Generate Sample Population Data
# -----------------------------
np.random.seed(42)  # For reproducibility

population_size = 1000

# Gender (Categorical Variable)
genders = np.random.choice(
    ['Male', 'Female', 'Non-Binary', 'Prefer Not to Say'],
    size=population_size,
    p=[0.48, 0.46, 0.04, 0.02]
)

# Age (Continuous Variable)
ages = np.random.normal(loc=35, scale=12, size=population_size)
ages = np.clip(ages, 18, 80).astype(int)

# -----------------------------
# Create Figure
# -----------------------------
plt.figure(figsize=(14, 6))

# =====================================
# Bar Chart - Gender Distribution
# =====================================
plt.subplot(1, 2, 1)

categories, counts = np.unique(genders, return_counts=True)

plt.bar(categories, counts,
        color=['steelblue', 'lightcoral', 'mediumseagreen', 'gold'],
        edgecolor='black')

plt.title("Distribution of Gender in Population")
plt.xlabel("Gender")
plt.ylabel("Number of Individuals")
plt.grid(axis='y', linestyle='--', alpha=0.6)

# Display count above each bar
for i, count in enumerate(counts):
    plt.text(i, count + 5, str(count),
             ha='center', fontsize=10)

# =====================================
# Histogram - Age Distribution
# =====================================
plt.subplot(1, 2, 2)

plt.hist(
    ages,
    bins=15,
    color='skyblue',
    edgecolor='black',
    alpha=0.8
)

plt.title("Age Distribution in Population")
plt.xlabel("Age (Years)")
plt.ylabel("Frequency")
plt.grid(axis='y', linestyle='--', alpha=0.6)

# -----------------------------
# Display Charts
# -----------------------------
plt.suptitle("Population Data Visualization", fontsize=16, fontweight='bold')

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()