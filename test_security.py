from security import detect_sql_injection

test_inputs = [
    "kaarthiga",
    "hello world",
    "' OR 1=1 --",
    "admin' OR '1'='1",
    "UNION SELECT password FROM users",
    "DROP TABLE users",
    "normal@email.com"
]

for text in test_inputs:

    result = detect_sql_injection(text)

    print("Input:", text)
    print("Result:", result)
    print("-" * 50)