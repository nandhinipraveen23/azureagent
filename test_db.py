from database.db import (
    get_all_employees,
    search_employee,
    get_employees_by_department,
    get_department_salary
)


print("\n========== ALL EMPLOYEES ==========")

employees = get_all_employees()
print(employees)

print("\n========== SEARCH EMPLOYEE ==========")

result = search_employee("Arun")
print(result)

print("\n========== IT DEPARTMENT ==========")

it_employees = get_employees_by_department("IT")
print(it_employees)

print("\n========== DEPARTMENT SALARY ==========")

salary = get_department_salary()
print(salary)