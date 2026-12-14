#!/usr/bin/env python
a = int(input("Enter the first number:\n"))
b = int(input("Enter the second number:\n"))
result = a * b
print(a, "x", b, "=", result)
if result > 0:
    print("The result is positive.")
elif result < 0:
    print("The result is negative.")
else:
    print("The result is positive and negative.")
