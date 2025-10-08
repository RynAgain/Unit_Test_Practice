"""
Configuration Manager Module
Configuration and settings management for unit testing practice.
"""

import os
import json
from typing import Dict, Any, Optional, Union

class ConfigManager:
    """A configuration manager class for handling application settings."""
    
    def __init__(self, config_file: Optional[str] = None):
        self._config_data = {}
        self._defaults = {
            'debug': False,
            'port': 8000,
            'host': 'localhost',
            'database_url': 'sqlite:///app.db',
            'log_level': 'INFO',
            'max_connections': 100,
            'timeout': 30,
            'api_version': 'v1'
        }
        
        if config_file:
            self.load_from_file(config_file)
    
    def load_from_file(self, config_file: str):
        """Load configuration from a JSON file."""
        if not os.path.exists(config_file):
            raise FileNotFoundError(f"Configuration file not found: {config_file}")
        
        try:
            with open(config_file, 'r', encoding='utf-8') as file:
                file_config = json.load(file)
                if not isinstance(file_config, dict):
                    raise ValueError("Configuration file must contain a JSON object")
                self._config_data.update(file_config)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in configuration file: {e}")
        except Exception as e:
            raise IOError(f"Failed to load configuration file: {e}")
    
    def load_from_dict(self, config_dict: Dict[str, Any]):
        """Load configuration from a dictionary."""
        if not isinstance(config_dict, dict):
            raise TypeError("Configuration must be a dictionary")
        
        self._config_data.update(config_dict)
    
    def load_from_env(self, prefix: str = "APP_"):
        """Load configuration from environment variables with a given prefix."""
        env_config = {}
        
        for key, value in os.environ.items():
            if key.startswith(prefix):
                config_key = key[len(prefix):].lower()
                
                # Try to convert to appropriate type
                converted_value = self._convert_env_value(value)
                env_config[config_key] = converted_value
        
        self._config_data.update(env_config)
    
    def _convert_env_value(self, value: str) -> Union[str, int, float, bool]:
        """Convert environment variable string to appropriate type."""
        # Boolean conversion
        if value.lower() in ('true', 'yes', '1', 'on'):
            return True
        elif value.lower() in ('false', 'no', '0', 'off'):
            return False
        
        # Number conversion
        try:
            if '.' in value:
                return float(value)
            else:
                return int(value)
        except ValueError:
            pass
        
        # Return as string if no conversion possible
        return value
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get a configuration value by key."""
        if key in self._config_data:
            return self._config_data[key]
        elif key in self._defaults:
            return self._defaults[key]
        else:
            return default
    
    def set(self, key: str, value: Any):
        """Set a configuration value."""
        if not isinstance(key, str) or not key.strip():
            raise ValueError("Configuration key must be a non-empty string")
        
        self._config_data[key] = value
    
    def has(self, key: str) -> bool:
        """Check if a configuration key exists."""
        return key in self._config_data or key in self._defaults
    
    def remove(self, key: str):
        """Remove a configuration key."""
        if key in self._config_data:
            del self._config_data[key]
        else:
            raise KeyError(f"Configuration key '{key}' not found")
    
    def get_all(self) -> Dict[str, Any]:
        """Get all configuration values."""
        result = self._defaults.copy()
        result.update(self._config_data)
        return result
    
    def validate_required_keys(self, required_keys: list):
        """Validate that all required keys are present."""
        missing_keys = []
        
        for key in required_keys:
            if not self.has(key):
                missing_keys.append(key)
        
        if missing_keys:
            raise ValueError(f"Missing required configuration keys: {', '.join(missing_keys)}")
        
        return True
    
    def save_to_file(self, config_file: str):
        """Save current configuration to a JSON file."""
        try:
            with open(config_file, 'w', encoding='utf-8') as file:
                json.dump(self._config_data, file, indent=2, ensure_ascii=False)
        except Exception as e:
            raise IOError(f"Failed to save configuration file: {e}")
    
    def reset_to_defaults(self):
        """Reset configuration to default values."""
        self._config_data.clear()
    
    def merge_config(self, other_config: 'ConfigManager'):
        """Merge another ConfigManager's settings into this one."""
        if not isinstance(other_config, ConfigManager):
            raise TypeError("Can only merge with another ConfigManager instance")
        
        self._config_data.update(other_config._config_data)


class DatabaseConfig:
    """Specialized configuration class for database settings."""
    
    def __init__(self, config_manager: ConfigManager):
        self._config = config_manager
        self._required_keys = ['database_url']
    
    def validate(self):
        """Validate database configuration."""
        self._config.validate_required_keys(self._required_keys)
        
        db_url = self._config.get('database_url')
        if not isinstance(db_url, str) or not db_url.strip():
            raise ValueError("Database URL must be a non-empty string")
        
        valid_schemes = ['sqlite://', 'postgresql://', 'mysql://', 'mongodb://']
        if not any(db_url.startswith(scheme) for scheme in valid_schemes):
            raise ValueError(f"Database URL must start with one of: {', '.join(valid_schemes)}")
        
        return True
    
    def get_connection_params(self) -> Dict[str, Any]:
        """Extract connection parameters from database URL."""
        self.validate()
        
        db_url = self._config.get('database_url')
        
        # Simple parsing for demonstration
        if db_url.startswith('sqlite://'):
            return {
                'type': 'sqlite',
                'database': db_url.replace('sqlite://', ''),
                'pool_size': self._config.get('db_pool_size', 5),
                'timeout': self._config.get('db_timeout', 30)
            }
        elif db_url.startswith('postgresql://'):
            return {
                'type': 'postgresql',
                'url': db_url,
                'pool_size': self._config.get('db_pool_size', 10),
                'timeout': self._config.get('db_timeout', 30)
            }
        else:
            return {
                'type': 'other',
                'url': db_url,
                'pool_size': self._config.get('db_pool_size', 5),
                'timeout': self._config.get('db_timeout', 30)
            }


class APIConfig:
    """Specialized configuration class for API settings."""
    
    def __init__(self, config_manager: ConfigManager):
        self._config = config_manager
    
    def get_base_url(self) -> str:
        """Get the API base URL."""
        host = self._config.get('host', 'localhost')
        port = self._config.get('port', 8000)
        version = self._config.get('api_version', 'v1')
        
        return f"http://{host}:{port}/api/{version}"
    
    def get_rate_limit(self) -> int:
        """Get the API rate limit."""
        return self._config.get('rate_limit', 1000)
    
    def is_debug_enabled(self) -> bool:
        """Check if debug mode is enabled."""
        return self._config.get('debug', False)
    
    def get_cors_settings(self) -> Dict[str, Any]:
        """Get CORS configuration settings."""
        return {
            'allow_origins': self._config.get('cors_origins', ['*']),
            'allow_methods': self._config.get('cors_methods', ['GET', 'POST', 'PUT', 'DELETE']),
            'allow_headers': self._config.get('cors_headers', ['*']),
            'allow_credentials': self._config.get('cors_credentials', True)
        }


def create_config_from_environment() -> ConfigManager:
    """Factory function to create a ConfigManager from environment variables."""
    config = ConfigManager()
    config.load_from_env('APP_')
    return config

def validate_production_config(config: ConfigManager) -> bool:
    """Validate configuration for production environment."""
    required_keys = ['database_url', 'secret_key', 'host', 'port']
    
    try:
        config.validate_required_keys(required_keys)
    except ValueError:
        return False
    
    # Additional production validations
    if config.get('debug', False):
        raise ValueError("Debug mode must be disabled in production")
    
    if config.get('secret_key') == 'default' or len(config.get('secret_key', '')) < 32:
        raise ValueError("Production requires a strong secret key (32+ characters)")
    
    return True

def merge_configs(*configs: ConfigManager) -> ConfigManager:
    """Merge multiple ConfigManager instances into one."""
    if not configs:
        return ConfigManager()
    
    result = ConfigManager()
    
    for config in configs:
        if not isinstance(config, ConfigManager):
            raise TypeError("All arguments must be ConfigManager instances")
        result.merge_config(config)
    
    return result