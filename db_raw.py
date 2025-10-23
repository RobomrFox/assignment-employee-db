import psycopg2

DB_CONFIG = {
    'host': 'localhost',
    'database': 'employee_db',
    'user': 'avipancholi',
    'password': '', 
    'port': 5432
}



def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def create_employees_table():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS employees(
                           employee_id SERIAL PRIMARY KEY,
                           first_name VARCHAR(50) NOT NULL,
                           last_name VARCHAR(50) NOT NULL,
                           email VARCHAR(100) UNIQUE NOT NULL,
                           hire_date DATE NOT NULL,
                           salary FLOAT NOT NULL
                           )
                        """)
            
            conn.commit()
            print("Employees table created successfully")