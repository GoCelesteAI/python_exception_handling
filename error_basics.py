# Error Basics

# Basic try/except
print("=== Basic Try/Except ===")
try:
  result = 10 / 0
except ZeroDivisionError:
  print("Cannot divide by zero!")

print()

# Catching ValueError
print("=== Catching ValueError ===")
try:
  number = int("hello")
except ValueError:
  print("Invalid number format!")

print()

# Multiple except clauses
print("=== Multiple Except ===")
items = [10, 0, "five"]
for item in items:
  try:
    result = 100 / int(item)
    print(f"  100 / {item} = {result}")
  except ZeroDivisionError:
    print(f"  {item}: cannot divide by zero")
  except ValueError:
    print(f"  {item}: not a valid number")

print()

# Catch-all with Exception
print("=== Catch-All ===")
try:
  data = [1, 2, 3]
  print(data[10])
except Exception as e:
  print(f"Error: {type(e).__name__}: {e}")

print()

# else clause
print("=== Else Clause ===")
for value in ["42", "abc"]:
  try:
    number = int(value)
  except ValueError:
    print(f"  '{value}' is not a number")
  else:
    print(f"  Converted '{value}' to {number}")
