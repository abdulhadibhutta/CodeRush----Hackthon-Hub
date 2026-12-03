
import getpass
import sys
from pathlib import Path

# Add backend folder to Python import path
sys.path.append(str(Path(__file__).resolve().parent))

from app.db.database import SessionLocal
from app.models.user import User
from app.services.auth import hash_password


def create_admin():

    db = SessionLocal()

    try:
        print("\n===== CodeRush Admin Account Creation =====\n")

        username = input("Enter admin username: ").strip()
        email = input("Enter admin email: ").strip().lower()
        password = getpass.getpass("Enter admin password: ")
        confirm_password = getpass.getpass("Confirm admin password: ")

        if not username or not email or not password:
            print("Error: All fields are required.")
            return

        if password != confirm_password:
            print("Error: Passwords do not match.")
            return

        if len(password) < 8:
            print("Error: Password must be at least 8 characters.")
            return

        if len(password.encode("utf-8")) > 72:
            print("Error: Password cannot exceed 72 bytes.")
            return

        existing_user = db.query(User).filter(
            (User.email == email) |
            (User.username == username)
        ).first()

        if existing_user:
            print("Error: Username or email already exists.")
            return

        admin = User(
            username=username,
            email=email,
            hashed_password=hash_password(password),
            role="admin"
        )

        db.add(admin)
        db.commit()
        db.refresh(admin)

        print("\nAdmin account created successfully!")
        print(f"Admin ID: {admin.id}")
        print(f"Username: {admin.username}")
        print(f"Email: {admin.email}")
        print(f"Role: {admin.role}")

    except Exception as error:
        db.rollback()
        print(f"Error creating admin: {error}")

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()
