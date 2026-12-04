#Medium Level
#4 Shopping Bill Generator
pen = 7
pencil = 2
wallet = 20
product = "pen"
products = {
    "pencil": (pencil, "pencils"),
    "pen": (pen, "pens"),
}
price, item_name = products[product]
quantity = wallet // price
remaining = wallet - (quantity * price)
print("You're getting", quantity, item_name)
print("Your remaining amount is", remaining)

#5 Employee Salary Calculator
employee_id = input("Enter employee ID: ")
employee_name = input("Enter employee name: ")
department = input("Enter department: ")
basic_salary = float(input("Enter basic salary: "))

hra = basic_salary * 0.20
da = basic_salary * 0.10
gross_salary = basic_salary + hra + da

print("\nEmployee Salary Details")
print("Employee ID:", employee_id)
print("Name:", employee_name)
print("Department:", department)
print("Basic Salary:", basic_salary)
print("HRA (20%):", hra)
print("DA (10%):", da)
print("Gross Salary:", gross_salary)


#procedural