from capability import CAPABILITY_CODE, verify_capability

print("Testing correct capability code:")

print(verify_capability(CAPABILITY_CODE))


print("\nTesting incorrect capability code:")

print(verify_capability("wrong-code"))


print("\nTesting empty capability code:")

print(verify_capability(""))