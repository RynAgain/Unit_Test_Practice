# Python Unit Testing Practice Scripts

This folder contains various Python modules designed as practice bases for writing unit tests. Each module focuses on different aspects of testing and provides realistic scenarios you'll encounter in real-world applications.

## Modules Overview

### 1. [`calculator.py`](calculator.py)
**Basic arithmetic operations and mathematical functions**
- Simple functions: `add()`, `subtract()`, `multiply()`, `divide()`
- Advanced functions: `power()`, `square_root()`, `factorial()`
- Utility functions: `is_even()`, `is_prime()`, `calculate_average()`
- **Testing Focus**: Basic function testing, exception handling (ZeroDivisionError, ValueError), edge cases with numbers

### 2. [`string_utils.py`](string_utils.py)
**String manipulation and text processing functions**
- Text operations: `reverse_string()`, `count_vowels()`, `is_palindrome()`
- Formatting: `capitalize_words()`, `remove_whitespace()`, `truncate_string()`
- Validation: `validate_email()`, `extract_domain()`
- Analysis: `count_character_frequency()`, `is_anagram()`
- **Testing Focus**: String handling, regex operations, input validation, edge cases with empty/special characters

### 3. [`data_validator.py`](data_validator.py)
**Input validation and data checking functions**
- Personal data: `validate_age()`, `validate_password()`, `validate_phone_number()`
- Financial: `validate_credit_card()` (Luhn algorithm)
- Network: `validate_ip_address()`, `validate_email()`
- General: `validate_range()`, `sanitize_input()`, `validate_json_structure()`
- **Testing Focus**: Complex validation logic, boundary testing, security considerations, type checking

### 4. [`file_operations.py`](file_operations.py)
**File I/O and filesystem operations**
- Basic I/O: `read_text_file()`, `write_text_file()`, `append_to_file()`
- File management: `copy_file()`, `delete_file()`, `backup_file()`
- Directory operations: `create_directory()`, `list_files_in_directory()`
- Structured data: `read_json_file()`, `write_json_file()`, `read_csv_file()`
- **Testing Focus**: Mocking file operations, testing I/O exceptions, temporary files, filesystem interactions

### 5. [`user_management.py`](user_management.py)
**Object-oriented classes for user management**
- **User class**: Basic user with properties, validation, login tracking
- **PremiumUser class**: Inheritance example with subscription features
- **UserManager class**: Collection management with CRUD operations
- **UserStats class**: Statistics and analytics calculations
- **Testing Focus**: OOP testing, inheritance, property testing, collection management, mock objects

### 6. [`exception_examples.py`](exception_examples.py)
**Custom exceptions and error handling patterns**
- Custom exception hierarchy: `ValidationError`, `ProcessingError`, `NetworkError`
- Error handling functions: `divide_with_custom_error()`, `process_user_data()`
- Simulation functions: `connect_to_database()`, `fetch_data_from_api()`
- Retry logic: `retry_operation()` with exponential backoff
- **Testing Focus**: Exception testing, custom exception handling, error propagation, retry mechanisms

### 7. [`config_manager.py`](config_manager.py)
**Configuration and settings management**
- **ConfigManager class**: Load from files, environment variables, dictionaries
- **DatabaseConfig class**: Specialized database configuration validation
- **APIConfig class**: API-specific configuration management
- Factory functions: `create_config_from_environment()`, `merge_configs()`
- **Testing Focus**: Configuration loading, environment variable mocking, validation logic, factory patterns

## Testing Scenarios to Practice

### Basic Testing Concepts
- **Arrange-Act-Assert pattern**: Set up test data, execute function, verify results
- **Test naming conventions**: Descriptive test method names
- **Test organization**: Group related tests in test classes

### Advanced Testing Techniques
- **Parameterized tests**: Test multiple inputs with `@pytest.mark.parametrize`
- **Fixtures**: Set up common test data and objects
- **Mocking**: Mock external dependencies (files, databases, APIs)
- **Exception testing**: Verify proper exception raising and handling
- **Property-based testing**: Generate random test inputs

### Edge Cases and Boundary Testing
- **Empty inputs**: Empty strings, lists, dictionaries
- **Null/None values**: Handle missing or null data
- **Type validation**: Test with wrong data types
- **Boundary values**: Test limits (min/max values, string lengths)
- **Invalid formats**: Test malformed data (emails, phone numbers, etc.)

### Integration Testing
- **File system interactions**: Test actual file operations
- **Configuration loading**: Test with real config files
- **Object interactions**: Test how classes work together

## Getting Started

1. Choose a module that interests you
2. Read through the functions and understand their purpose
3. Start with simple test cases for basic functionality
4. Add edge cases and error conditions
5. Practice mocking external dependencies
6. Experiment with different testing frameworks (unittest, pytest)

## Example Test Structure

```python
import pytest
from practice.calculator import add, divide

class TestCalculator:
    def test_add_positive_numbers(self):
        result = add(2, 3)
        assert result == 5
    
    def test_divide_by_zero_raises_exception(self):
        with pytest.raises(ZeroDivisionError):
            divide(10, 0)
    
    @pytest.mark.parametrize("a,b,expected", [
        (1, 1, 2),
        (0, 5, 5),
        (-1, 1, 0),
    ])
    def test_add_various_inputs(self, a, b, expected):
        assert add(a, b) == expected
```

## Tips for Effective Testing

1. **Start simple**: Begin with basic happy path tests
2. **Test edge cases**: Empty inputs, boundary values, invalid data
3. **Use descriptive names**: Test names should explain what they're testing
4. **One assertion per test**: Keep tests focused and specific
5. **Mock external dependencies**: Don't rely on actual files, databases, or networks
6. **Test both success and failure paths**: Verify exceptions are raised when expected
7. **Use fixtures for setup**: Avoid code duplication in test setup
8. **Keep tests independent**: Tests should not depend on each other

Happy testing! 🧪