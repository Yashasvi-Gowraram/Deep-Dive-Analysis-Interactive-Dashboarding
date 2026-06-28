import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel("employee_dataset.xlsx")

# --- SEGMENTATION ANALYSIS ---

# Segment by Salary Bands
df["Salary Band"] = pd.cut(df["Annual Salary (INR)"],
    bins=[0, 400000, 700000, 1000000, float("inf")],
    labels=["Low", "Mid", "High", "Premium"])

# Plot 1: Salary Distribution by Department
plt.figure(figsize=(10, 5))
sns.boxplot(data=df, x="Department", y="Annual Salary (INR)")
plt.title("Salary Distribution by Department")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("salary_by_dept.png")
plt.show()

# Plot 2: Performance vs Experience
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Experience (Years)", y="Performance Rating", hue="Department")
plt.title("Performance Rating vs Experience")
plt.tight_layout()
plt.savefig("perf_vs_exp.png")
plt.show()

# Plot 3: Headcount by Department
plt.figure(figsize=(8, 5))
df["Department"].value_counts().plot(kind="bar", color="steelblue")
plt.title("Employee Count by Department")
plt.tight_layout()
plt.savefig("headcount.png")
plt.show()

print("Charts saved!")