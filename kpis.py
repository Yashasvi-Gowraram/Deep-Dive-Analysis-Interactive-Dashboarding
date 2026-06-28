import pandas as pd

df = pd.read_excel("employee_dataset.xlsx")

# KPI 1: Average Salary by Department
avg_salary = df.groupby("Department")["Annual Salary (INR)"].mean()

# KPI 2: Average Performance Rating
avg_rating = df["Performance Rating"].mean()

# KPI 3: Average Experience
avg_exp = df["Experience (Years)"].mean()

# KPI 4: Employee Count per Department
dept_count = df["Department"].value_counts()

# KPI 5: High Performers (Rating >= 4.0)
high_performers = df[df["Performance Rating"] >= 4.0].shape[0]
high_performer_rate = (high_performers / len(df)) * 100

print("=== CORE KPIs ===")
print(f"\n1. Avg Salary by Dept:\n{avg_salary}")
print(f"\n2. Avg Performance Rating: {avg_rating:.2f}")
print(f"\n3. Avg Experience: {avg_exp:.1f} years")
print(f"\n4. Employees per Dept:\n{dept_count}")
print(f"\n5. High Performer Rate: {high_performer_rate:.1f}%")