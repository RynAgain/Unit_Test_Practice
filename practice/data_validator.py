"""
Data Validation Module
Various data validation functions for unit testing practice.
"""

def validate_age(age):
    """Validate age input. Must be integer between 0 and 150."""
    if not isinstance(age, int):
        raise TypeError("Age must be an integer")
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age cannot be greater than 150")
    return True

def validate_password(password):
    """
    Validate password strength.
    Requirements: at least 8 characters, contains uppercase, lowercase, digit, and special char.
    """
    if not isinstance(password, str):
        raise TypeError("Password must be a string")
    
    if len(password) < 8:
        return False
    
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)
    
    return has_upper and has_lower and has_digit and has_special

def validate_phone_number(phone):
    """Validate US phone number format (XXX-XXX-XXXX or XXXXXXXXXX)."""
    import re
    if not isinstance(phone, str):
        return False
    
    # Remove all non-digit characters
    digits_only = re.sub(r'\D', '', phone)
    
    # Check if it's exactly 10 digits
    if len(digits_only) != 10:
        return False
    
    # Check if it starts with valid area code (not 0 or 1)
    if digits_only[0] in '01':
        return False
    
    return True

def validate_credit_card(card_number):
    """Validate credit card number using Luhn algorithm."""
    if not isinstance(card_number, str):
        return False
    
    # Remove spaces and dashes
    card_number = card_number.replace(' ', '').replace('-', '')
    
    # Check if all characters are digits
    if not card_number.isdigit():
        return False
    
    # Check length (13-19 digits for most cards)
    if len(card_number) < 13 or len(card_number) > 19:
        return False
    
    # Luhn algorithm
    total = 0
    reverse_digits = card_number[::-1]
    
    for i, digit in enumerate(reverse_digits):
        n = int(digit)
        if i % 2 == 1:  # Every second digit from right
            n *= 2
            if n > 9:
                n = n // 10 + n % 10
        total += n
    
    return total % 10 == 0

def validate_ip_address(ip):
    """Validate IPv4 address format."""
    if not isinstance(ip, str):
        return False
    
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            # Check for leading zeros (except for '0' itself)
            if len(part) > 1 and part[0] == '0':
                return False
        except ValueError:
            return False
    
    return True

def validate_date_format(date_string, format_type="YYYY-MM-DD"):
    """Validate date string format."""
    import re
    from datetime import datetime
    
    if not isinstance(date_string, str):
        return False
    
    if format_type == "YYYY-MM-DD":
        pattern = r'^\d{4}-\d{2}-\d{2}$'
        if not re.match(pattern, date_string):
            return False
        
        try:
            datetime.strptime(date_string, '%Y-%m-%d')
            return True
        except ValueError:
            return False
    
    return False

def validate_range(value, min_val, max_val):
    """Validate that a value is within a specified range."""
    if not isinstance(value, (int, float)):
        raise TypeError("Value must be a number")
    
    return min_val <= value <= max_val

def sanitize_input(user_input):
    """Sanitize user input by removing potentially dangerous characters."""
    if not isinstance(user_input, str):
        return str(user_input)
    
    # Remove HTML tags and script tags
    import re
    cleaned = re.sub(r'<[^>]*>', '', user_input)
    
    # Remove potentially dangerous characters
    dangerous_chars = ['<', '>', '"', "'", '&', ';']
    for char in dangerous_chars:
        cleaned = cleaned.replace(char, '')
    
    return cleaned.strip()

def validate_json_structure(data, required_fields):
    """Validate that a dictionary contains all required fields."""
    if not isinstance(data, dict):
        return False
    
    if not isinstance(required_fields, list):
        return False
    
    return all(field in data for field in required_fields)

def validate_list_type(data, expected_type):
    """Validate that all items in a list are of the expected type."""
    if not isinstance(data, list):
        return False
    
    return all(isinstance(item, expected_type) for item in data)