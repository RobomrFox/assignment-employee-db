from sqlalchemy import create_engine, Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from datetime import date

engine = create_engine("postgresql://avipancholi@localhost:5432/employee_db", echo=False)

Base = declarative_base()


class Employee(Base):
    __tablename__ = 'employee'
    employee_id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    hire_date = Column(Date, nullable=False)
    salary = Column(Float, nullable=False)

    def __repr__(self):
        return f'Employee Id: {self.employee_id}, name: {self.first_name} {self.last_name}, email: {self.email}'
    



Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

print("Tables created successfully!")



def insert_employee(first_name, last_name, email, hire_date, salary):
    session = Session()
    try:
        new_employee = Employee(
            first_name=first_name,
            last_name=last_name,
            email=email,
            hire_date=hire_date,
            salary=salary
        )
        
        # Add to session and commit
        session.add(new_employee)
        session.commit()
        print(f"Employee added: {new_employee}")
        return new_employee
    except Exception as e:
        session.rollback()
        print(f"Error adding employee: {e}")
    finally:
        session.close()


def get_employees():
    session = Session()

    try: 
        employees = session.query(Employee).all()
        print('All Employess so far')
        for emp in employees: 
            print(emp)
        return employees
    finally:
        session.close()

def get_employee(employee_id):
    session = Session()

    try:
        employee = session.query(Employee).filter(Employee.employee_id == employee_id).first()

        if employee: 
            print('Employee found', employee)
        else: 
            print('Employee not found')
        return employee
    finally:
        session.close()

def get_employees_min_salary(min_salary):
    session = Session()

    try:
        employees = session.query(Employee).filter(Employee.salary > min_salary).all()
        print('Employee with salary more than', min_salary)

        for emp in employees:
            print(emp)
        return employees
    finally:
        session.close()

def get_employees_by_hire_date(hire_date_after):
    session = Session()
    try:
        employees = session.query(Employee).filter(Employee.hire_date > hire_date_after).all()
        print(f'Employees hired after {hire_date_after}')
        for emp in employees:
            print(f'{emp} - Hired: {emp.hire_date}')
        return employees
    finally:
        session.close()


def update_employee_salary(employee_id, percentage):
    session = Session()

    try:
        employee = session.query(Employee).filter(Employee.employee_id == employee_id).first()

        if employee:
            old_salary = employee.salary
            employee.salary *= (1+percentage/100)
            session.commit()

            print(f'New Salary {employee.last_name}, {employee.first_name}, id: {employee.employee_id} from {old_salary} to new salary: {employee.salary}')
        else:
            print('No Employee found')

        return employee
    except Exception as e:
        session.rollback()
        print('Error, Not able to increae the salary')
    finally:
        session.close()


def delete_employee(employee_id):
    session = Session()

    try:
        employee = session.query(Employee).filter(Employee.employee_id == employee_id).first()

        if employee:
            name = f'{employee.last_name}, {employee.first_name}'
            session.delete(employee)
            session.commit()

            print(f'Deleted employee {name}, id: {employee_id}')
        else:
            print('No Employee found')

        return employee
    except Exception as e:
        session.rollback()
        print('Error, Not able to delete the employee')
    finally:
        session.close()


# insert_employee("John", "Doe", "john@example.com", date(2020, 1, 15), 55000.0)
# insert_employee("Jane", "Smith", "jane@example.com", date(2021, 3, 20), 62000.0)
# insert_employee("Bob", "Johnson", "bob@example.com", date(2019, 7, 10), 48000.0)

get_employees()
get_employee(2)

get_employees_min_salary(50000)

# Test hire date filter
get_employees_by_hire_date(date(2020, 1, 1))
