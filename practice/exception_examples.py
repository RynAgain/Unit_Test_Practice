"""
Exception Handling Examples
Various functions with custom exceptions for unit testing practice.
"""

class CustomError(Exception):
    """Base custom exception class."""
    pass

class ValidationError(CustomError):
    """Raised when validation fails."""
    pass

class ProcessingError(CustomError):
    """Raised when processing fails."""
    pass

class ConfigurationError(CustomError):
    """Raised when configuration is invalid."""
    pass

class NetworkError(CustomError):
    """Raised when network operations fail."""
    pass

class DatabaseError(CustomError):
    """Raised when database operations fail."""
    pass


def divide_with_custom_error(a, b):
    """Divide two numbers with custom error handling."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValidationError("Both arguments must be numbers")
    
    if b == 0:
        raise ProcessingError("Division by zero is not allowed")
    
    return a / b

def process_user_data(user_data):
    """Process user data with various validation checks."""
    if not isinstance(user_data, dict):
        raise ValidationError("User data must be a dictionary")
    
    required_fields = ['name', 'email', 'age']
    missing_fields = [field for field in required_fields if field not in user_data]
    
    if missing_fields:
        raise ValidationError(f"Missing required fields: {', '.join(missing_fields)}")
    
    if not isinstance(user_data['age'], int) or user_data['age'] < 0:
        raise ValidationError("Age must be a non-negative integer")
    
    if '@' not in user_data['email']:
        raise ValidationError("Invalid email format")
    
    if len(user_data['name'].strip()) == 0:
        raise ValidationError("Name cannot be empty")
    
    return {"status": "success", "processed_data": user_data}

def connect_to_database(connection_string):
    """Simulate database connection with error handling."""
    if not connection_string:
        raise ConfigurationError("Connection string cannot be empty")
    
    if not connection_string.startswith(('postgresql://', 'mysql://', 'sqlite://')):
        raise ConfigurationError("Invalid database connection string format")
    
    # Simulate connection failure
    if 'invalid' in connection_string.lower():
        raise DatabaseError("Failed to connect to database: Invalid credentials")
    
    if 'timeout' in connection_string.lower():
        raise NetworkError("Database connection timeout")
    
    return {"status": "connected", "connection": connection_string}

def fetch_data_from_api(url, timeout=30):
    """Simulate API data fetching with error handling."""
    if not isinstance(url, str) or not url.strip():
        raise ValidationError("URL must be a non-empty string")
    
    if not url.startswith(('http://', 'https://')):
        raise ValidationError("URL must start with http:// or https://")
    
    if timeout <= 0:
        raise ValidationError("Timeout must be positive")
    
    # Simulate various network errors
    if 'notfound' in url.lower():
        raise NetworkError("API endpoint not found (404)")
    
    if 'unauthorized' in url.lower():
        raise NetworkError("Unauthorized access (401)")
    
    if 'timeout' in url.lower():
        raise NetworkError("Request timeout")
    
    if 'servererror' in url.lower():
        raise NetworkError("Internal server error (500)")
    
    return {"status": "success", "data": {"message": "API data retrieved"}}

def parse_configuration_file(config_data):
    """Parse configuration with comprehensive error handling."""
    if config_data is None:
        raise ConfigurationError("Configuration data cannot be None")
    
    if not isinstance(config_data, dict):
        raise ConfigurationError("Configuration must be a dictionary")
    
    required_sections = ['database', 'api', 'logging']
    missing_sections = [section for section in required_sections if section not in config_data]
    
    if missing_sections:
        raise ConfigurationError(f"Missing configuration sections: {', '.join(missing_sections)}")
    
    # Validate database section
    db_config = config_data['database']
    if not isinstance(db_config, dict):
        raise ConfigurationError("Database configuration must be a dictionary")
    
    if 'host' not in db_config or not db_config['host']:
        raise ConfigurationError("Database host is required")
    
    # Validate API section
    api_config = config_data['api']
    if not isinstance(api_config, dict):
        raise ConfigurationError("API configuration must be a dictionary")
    
    if 'base_url' not in api_config:
        raise ConfigurationError("API base_url is required")
    
    return {"status": "valid", "config": config_data}

def safe_list_access(data_list, index):
    """Safely access list elements with proper error handling."""
    if not isinstance(data_list, list):
        raise ValidationError("First argument must be a list")
    
    if not isinstance(index, int):
        raise ValidationError("Index must be an integer")
    
    if len(data_list) == 0:
        raise ProcessingError("Cannot access elements of empty list")
    
    try:
        return data_list[index]
    except IndexError:
        raise ProcessingError(f"Index {index} is out of range for list of length {len(data_list)}")

def process_file_with_cleanup(filepath, operation):
    """Process a file with proper cleanup and error handling."""
    if not isinstance(filepath, str) or not filepath.strip():
        raise ValidationError("Filepath must be a non-empty string")
    
    if not callable(operation):
        raise ValidationError("Operation must be callable")
    
    file_handle = None
    try:
        # Simulate file opening
        if 'nonexistent' in filepath.lower():
            raise FileNotFoundError(f"File not found: {filepath}")
        
        if 'permission' in filepath.lower():
            raise PermissionError(f"Permission denied: {filepath}")
        
        # Simulate successful file opening
        file_handle = {"filepath": filepath, "status": "open"}
        
        # Execute the operation
        result = operation(file_handle)
        
        return {"status": "success", "result": result}
    
    except FileNotFoundError:
        raise ProcessingError(f"Could not process file: {filepath} not found")
    except PermissionError:
        raise ProcessingError(f"Could not process file: Permission denied for {filepath}")
    except Exception as e:
        raise ProcessingError(f"Unexpected error during file processing: {str(e)}")
    
    finally:
        # Cleanup
        if file_handle:
            file_handle["status"] = "closed"

def retry_operation(operation, max_retries=3):
    """Retry an operation with exponential backoff."""
    if not callable(operation):
        raise ValidationError("Operation must be callable")
    
    if not isinstance(max_retries, int) or max_retries < 1:
        raise ValidationError("Max retries must be a positive integer")
    
    last_error = None
    
    for attempt in range(max_retries):
        try:
            return operation()
        except NetworkError as e:
            last_error = e
            if attempt == max_retries - 1:
                break
            # Simulate waiting between retries
            continue
        except Exception as e:
            # Don't retry for non-network errors
            raise ProcessingError(f"Operation failed: {str(e)}")
    
    raise ProcessingError(f"Operation failed after {max_retries} attempts. Last error: {str(last_error)}")

def validate_and_transform_data(data, schema):
    """Validate data against a schema and transform it."""
    if data is None:
        raise ValidationError("Data cannot be None")
    
    if not isinstance(schema, dict):
        raise ValidationError("Schema must be a dictionary")
    
    if not isinstance(data, dict):
        raise ValidationError("Data must be a dictionary")
    
    transformed_data = {}
    
    for field, field_schema in schema.items():
        if field_schema.get('required', False) and field not in data:
            raise ValidationError(f"Required field '{field}' is missing")
        
        if field in data:
            value = data[field]
            expected_type = field_schema.get('type')
            
            if expected_type and not isinstance(value, expected_type):
                raise ValidationError(f"Field '{field}' must be of type {expected_type.__name__}")
            
            # Apply transformation if specified
            transform_func = field_schema.get('transform')
            if transform_func and callable(transform_func):
                try:
                    transformed_data[field] = transform_func(value)
                except Exception as e:
                    raise ProcessingError(f"Failed to transform field '{field}': {str(e)}")
            else:
                transformed_data[field] = value
    
    return transformed_data