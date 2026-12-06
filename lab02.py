

name = input("Enter your Employee name: ")
emp_id = int(input("Enter your Employee ID: "))
salary = float(input("Enter your Employee salary: "))
dep = input("Enter your Employee department: ")
active_input = input("Is the Employee active? (yes/no): ")

if active_input.lower() == "yes":
    is_active = True
else:
    is_active = False


print("--- Employee Data Types ---")

print("Employee name:", name)
print("Data type:", type(name))
print("Employee ID:", emp_id)
print("Data type:", type(emp_id))
print("Employee salary:", salary)
print("Data type:", type(salary))
print("Employee department:", dep)
print("Data type:", type(dep))
print("Employee active:", is_active)
print("Data type:", type(is_active))

print("--- Employee Details ---")

print("Name       :", name)
print("ID         :", emp_id)
print("Salary     :", salary)
print("Department :", dep)
print("Active     :", is_active)
  
