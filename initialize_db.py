from src.database import create_users_table, create_user

def initialize_database():
    create_users_table()
    try:
        create_user(
            username='admin',
            password='admin',
            email='admin@example.com',
            full_name='Admin User',
            role='admin'
        )
        print("Default admin user created.")
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    initialize_database()