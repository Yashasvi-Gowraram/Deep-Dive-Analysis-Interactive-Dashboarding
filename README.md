# 🧑‍💼 Employee Deep-Dive Analysis & Interactive Dashboard

---

## 📌 Project Overview

This project performs a **deep-dive analysis** on an employee dataset and builds an **interactive dashboard** to surface core HR KPIs. It covers segmentation analysis, performance insights, and salary trends across departments.

---

## 📁 Project Structure

```
employee_dashboard/
├── employee_dataset.xlsx   # Raw employee data (100 records, 9 columns)
├── kpis.py                 # Core KPI calculations
├── analysis.py             # Deep-dive charts & segmentation analysis
├── dashboard.py            # Interactive Dash dashboard
├── salary_by_dept.png      # Chart: Avg salary by department
├── perf_vs_exp.png         # Chart: Performance vs Experience scatter
├── headcount.png           # Chart: Employee headcount by department
└── README.md               # Project documentation
```

---

## 📊 Dataset

| Column | Description |
|--------|-------------|
| Employee ID | Unique identifier |
| Name | Employee name |
| Department | Team/department |
| City | Work location |
| Education | Highest qualification |
| Experience (Years) | Total work experience |
| Annual Salary (INR) | Yearly compensation |
| Performance Rating | Rating out of 5 |
| Joining Year | Year employee joined |

- **Rows:** 100 employees
- **Columns:** 9 features

---

## 🎯 Core KPIs Defined

| # | KPI | Formula |
|---|-----|---------|
| 1 | Average Salary by Department | `Mean(Annual Salary)` grouped by Department |
| 2 | Average Performance Rating | `Mean(Performance Rating)` across all employees |
| 3 | Average Experience | `Mean(Experience Years)` across all employees |
| 4 | Employee Count per Department | `COUNT` grouped by Department |
| 5 | High Performer Rate | `(Employees with Rating ≥ 4.0 / Total) × 100` |

---

## 🔍 Deep-Dive Analysis

### Segmentation Analysis
- Employees segmented into **Salary Bands**: Low / Mid / High / Premium
- Performance compared across experience levels and departments

### Charts Generated
- 📦 **Box Plot** — Salary distribution by department
- 🔵 **Scatter Plot** — Performance Rating vs Experience (colored by dept)
- 📊 **Bar Chart** — Headcount per department

---

## 📈 Interactive Dashboard

Built using **Plotly Dash** with:
- 🔽 Dropdown filter to select one or multiple departments
- 📊 Bar chart — Average salary by department
- 🔵 Scatter chart — Performance vs Experience
- 📉 Histogram — Performance rating distribution

All charts update **live** when the filter changes.

---

## ⚙️ Setup & Installation

### 1. Clone / Download the project
```bash
cd employee_dashboard
```

### 2. (Recommended) Create a virtual environment
```bash
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install pandas openpyxl matplotlib seaborn plotly dash
```

---

## ▶️ How to Run

### Step 1 — View KPIs
```bash
python kpis.py
```

### Step 2 — Generate Analysis Charts
```bash
python analysis.py
```

### Step 3 — Launch Interactive Dashboard
```bash
python dashboard.py
```
Then open your browser at: **http://127.0.0.1:8050**