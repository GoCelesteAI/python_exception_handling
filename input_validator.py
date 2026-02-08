# Input Validator

# Custom exception
class ValidationError(Exception):
  pass

# Validate email
def validate_email(email):
  if "@" not in email or "." not in email:
    raise ValidationError(f"Invalid email: {email}")
  return True

# Validate age
def validate_age(age):
  if not isinstance(age, int):
    raise ValidationError(f"Age must be integer, got {type(age).__name__}")
  if age < 0 or age > 150:
    raise ValidationError(f"Age {age} out of range 0-150")
  return True

# Validate password
def validate_password(password):
  if len(password) < 8:
    raise ValidationError("Password must be 8+ characters")
  if not any(c.isupper() for c in password):
    raise ValidationError("Password needs uppercase letter")
  return True

# Test validators
print("=== Test Validators ===")
tests = [
  ("Email", lambda: validate_email("alice@example.com")),
  ("Email", lambda: validate_email("invalid")),
  ("Age", lambda: validate_age(25)),
  ("Age", lambda: validate_age(-5)),
  ("Pass", lambda: validate_password("Strong1Pass")),
  ("Pass", lambda: validate_password("weak"))
]
for name, test in tests:
  try:
    test()
    print(f"  {name}: Valid")
  except ValidationError as e:
    print(f"  {name}: {e}")

print()

# Batch validation
print("=== Batch Validation ===")
users = [
  {"name": "Alice", "email": "alice@mail.com", "age": 30},
  {"name": "Bob", "email": "invalid", "age": 25},
  {"name": "Charlie", "email": "charlie@mail.com", "age": -5},
  {"name": "Diana", "email": "diana@mail.com", "age": 28}
]
valid = []
errors = []
for user in users:
  try:
    validate_email(user["email"])
    validate_age(user["age"])
    valid.append(user["name"])
  except ValidationError as e:
    errors.append(f"{user['name']}: {e}")

print(f"Valid users: {valid}")
print(f"Errors ({len(errors)}):")
for error in errors:
  print(f"  {error}")
