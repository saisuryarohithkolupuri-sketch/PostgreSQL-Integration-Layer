# app.py

from database import engine, SessionLocal
from models import Base
from crud import create_user, get_users

# Create tables
Base.metadata.create_all(bind=engine)

# Create database session
db = SessionLocal()

print("=== PostgreSQL Integration Layer ===")

while True:

    print("\n1. Add User")
    print("2. View Users")
    print("3. Exit")

    choice = input("\nEnter choice: ")

    if choice == "1":

        name = input("Enter name: ")
        email = input("Enter email: ")

        user = create_user(db, name, email)

        print(f"\nUser Created: {user.name}")

    elif choice == "2":

        users = get_users(db)

        print("\n=== Users List ===")

        for user in users:
            print(f"ID: {user.id} | Name: {user.name} | Email: {user.email}")

    elif choice == "3":

        print("Exiting...")
        break

    else:
        print("Invalid choice")