from database import initialize_database, add_user, search_user
from werkzeug.security import generate_password_hash

# Create database and tables
initialize_database()

# Create a test user
username = "testuser"
password_hash = generate_password_hash("Test@123")

result = add_user(
    username,
    password_hash,
    "Test sensitive information"
)

if result:
    print("User inserted successfully!")
else:
    print("User already exists!")

# Search for user
user = search_user("testuser")

if user:
    print("\nUser found!")
    print("Username:", user["username"])
    print("Password Hash:", user["password_hash"])
    print("Sensitive Data:", user["sensitive_data"])
else:
    print("User not found!")

# SQL injection test
attack = "' OR 1=1 --"

user = search_user(attack)

print("\nInjection Test:")
print("Search Input:", attack)
print("Result:", user)