import math

employee_name=input("Please Enter Your Name: ")
basic_salary=int(input("Please Enter Your Basic Salary: "))
bonus_percentage=float(input("Please Enter Your Bonus percentage: "))
tax_rate=float(input("Please Enter Your Tax Rate: "))

print("Employee Name :",employee_name)
print("Basic Salary :",basic_salary)
print("Bonus :",bonus_percentage*basic_salary)
print("Tax :",tax_rate*basic_salary)
print("Final Salary :",math.ceil(basic_salary+bonus_percentage*basic_salary-tax_rate*basic_salary))
print("Square Roots of Bonus :",math.sqrt(bonus_percentage*basic_salary))