# Error Handling

# finally clause
print("=== Finally Clause ===")
try:
  print("  Opening resource...")
  result = 10 / 2
except ZeroDivisionError:
  print("  Division error!")
else:
  print(f"  Result: {result}")
finally:
  print("  Closing resource...")

print()

# Full try/except/else/finally
print("=== Full Pattern ===")
for x in [5, 0]:
  print(f"  Trying 10 / {x}:")
  try:
    result = 10 / x
  except ZeroDivisionError:
    print("    Error: division by zero")
  else:
    print(f"    Result: {result}")
  finally:
    print("    Done with this attempt")

print()

# Raising exceptions
print("=== Raising Exceptions ===")
def validate_age(age):
  if age < 0:
    raise ValueError("Age cannot be negative")
  if age > 150:
    raise ValueError("Age seems unrealistic")
  return f"Age {age} is valid"

for test_age in [25, -5, 200]:
  try:
    result = validate_age(test_age)
    print(f"  {result}")
  except ValueError as e:
    print(f"  Age {test_age}: {e}")

print()

# Nested try/except
print("=== Nested Try/Except ===")
data = {"users": ["Alice", "Bob"]}
try:
  users = data["users"]
  try:
    print(f"  Third user: {users[2]}")
  except IndexError:
    print("  No third user found")
except KeyError:
  print("  No users key found")
