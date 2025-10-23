from db_orm import *

def main():
    print("Hello from assignment-employee-db!")

    insert_employee("John", "Doe", "john@example.com", date(2020, 1, 15), 55000.0)
    insert_employee("Jane", "Smith", "jane@example.com", date(2021, 3, 20), 62000.0)
    insert_employee("Bob", "Johnson", "bob@example.com", date(2019, 7, 10), 48000.0)

    get_employees()

    get_employee(2)

    get_employees_min_salary(50000)

    get_employees_by_hire_date(date(2020, 1, 1))

    update_employee_salary(1, 10)

    delete_employee(3)

    get_employees()


    

if __name__ == "__main__":
    main()
