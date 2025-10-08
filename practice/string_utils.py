"""
String Utilities Module
Various string manipulation functions for unit testing practice.
"""

def reverse_string(text):
    """Reverse a string."""
    return text[::-1]

def count_vowels(text):
    """Count the number of vowels in a string."""
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

def is_palindrome(text):
    """Check if a string is a palindrome (ignoring case and spaces)."""
    cleaned = ''.join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]

def capitalize_words(text):
    """Capitalize the first letter of each word."""
    return ' '.join(word.capitalize() for word in text.split())

def remove_whitespace(text):
    """Remove all whitespace from a string."""
    return ''.join(text.split())

def count_words(text):
    """Count the number of words in a string."""
    if not text.strip():
        return 0
    return len(text.split())

def extract_numbers(text):
    """Extract all numbers from a string and return as a list of integers."""
    import re
    return [int(match) for match in re.findall(r'\d+', text)]

def replace_substring(text, old, new):
    """Replace all occurrences of old substring with new substring."""
    return text.replace(old, new)

def truncate_string(text, max_length, suffix="..."):
    """Truncate a string to max_length characters, adding suffix if truncated."""
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix

def validate_email(email):
    """Basic email validation (simplified for testing purposes)."""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def generate_slug(text):
    """Convert text to a URL-friendly slug."""
    import re
    # Convert to lowercase and replace spaces/special chars with hyphens
    slug = re.sub(r'[^\w\s-]', '', text.lower())
    slug = re.sub(r'[-\s]+', '-', slug)
    return slug.strip('-')

def count_character_frequency(text):
    """Return a dictionary with character frequency count."""
    frequency = {}
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1
    return frequency

def is_anagram(str1, str2):
    """Check if two strings are anagrams of each other."""
    return sorted(str1.lower()) == sorted(str2.lower())

def extract_domain(email):
    """Extract domain from an email address."""
    if '@' not in email:
        raise ValueError("Invalid email format")
    return email.split('@')[1]