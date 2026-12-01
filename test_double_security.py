from app import app
from database import search_user

client = app.test_client()

# Layer 1: Test web application blocking
response = client.post("/secure-operation", data={
    "username": "' OR 1=1 --",
    "password": "normalpassword123",
    "sensitive_data": "test information",
    "capability_code": "wrongcode"
})

if b"SQL injection attempt detected and blocked!" in response.data:
    print("Layer 1 PASSED: Malicious input blocked.")
else:
    print("Layer 1 FAILED!")

# Layer 2: Test parameterized database query
result = search_user("' OR 1=1 --")

if result is None:
    print("Layer 2 PASSED: SQL injection cannot retrieve database records.")
else:
    print("Layer 2 FAILED!")

print("\nDouble-layer security verification completed.")