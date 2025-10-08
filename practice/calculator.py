"""
Basic Calculator Module
A simple calculator with various arithmetic operations for unit testing practice.
"""

def add(a, b):
    """Add two numbers together."""
    return a + b

def subtract(a, b):
    """Subtract b from a."""
    return a - b

def multiply(a, b):
    """Multiply two numbers."""
    return a * b

def divide(a, b):
    """Divide a by b. Raises ZeroDivisionError if b is zero."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

def power(base, exponent):
    """Raise base to the power of exponent."""
    return base ** exponent

def square_root(number):
    """Calculate square root of a number. Raises ValueError for negative numbers."""
    if number < 0:
        raise ValueError("Cannot calculate square root of negative number")
    return number ** 0.5

def factorial(n):
    """Calculate factorial of n. Raises ValueError for negative numbers."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def is_even(number):
    """Check if a number is even."""
    return number % 2 == 0

def is_prime(number):
    """Check if a number is prime."""
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True

def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot calculate average of empty list")
    return sum(numbers) / len(numbers)