import pandas as pd
import matplotlib.pyplot as plt

# Load employee data
df = pd.read_csv("Task1_Matplotlib/employees.csv")

# Display employee data
print(df)

# Calculate average salary by department
avg_salary = df.groupby("department")["salary"].mean()

# Create bar chart
plt.bar(avg_salary.index, avg_salary.values)

# Add chart title and labels
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Display salary values on top of bars
for i, value in enumerate(avg_salary.values):
    plt.text(i, value, f"{value:.0f}", ha="center")

# Save chart as PNG
plt.savefig("Task1_Matplotlib/average_salary_by_department.png")

# Display chart
plt.show()

# Create salary histogram with 5 bins
plt.hist(df["salary"], bins=5, edgecolor="black")

# Add title and labels
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

# Save chart
plt.savefig("Task1_Matplotlib/salary_distribution.png")

# Display chart
plt.show()

# Create scatter plot for each department
for department in df["department"].unique():
    department_data = df[df["department"] == department]

    plt.scatter(
        department_data["id"],
        department_data["salary"],
        label=department
    )

# Add title and labels
plt.title("Employee ID vs Salary by Department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")

# Display department legend
plt.legend()

# Save chart
plt.savefig("Task1_Matplotlib/employee_scatter_plot.png")

# Display chart
plt.show()

# Monthly sales data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

# Create line chart with markers
plt.plot(months, sales, marker="o")

# Add title and labels
plt.title("Monthly Sales (Jan - Jun)")
plt.xlabel("Month")
plt.ylabel("Sales")

# Save chart
plt.savefig("Task1_Matplotlib/monthly_sales_line_chart.png")

# Display chart
plt.show()