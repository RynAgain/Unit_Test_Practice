"""
User Management Module
Class-based examples for object-oriented unit testing practice.
"""

from datetime import datetime, date
from typing import List, Optional

class User:
    """A basic user class for testing object-oriented code."""
    
    def __init__(self, username: str, email: str, age: int):
        if not username or not isinstance(username, str):
            raise ValueError("Username must be a non-empty string")
        if not email or '@' not in email:
            raise ValueError("Invalid email address")
        if not isinstance(age, int) or age < 0:
            raise ValueError("Age must be a non-negative integer")
        
        self._username = username
        self._email = email
        self._age = age
        self._created_at = datetime.now()
        self._is_active = True
        self._login_count = 0
        self._last_login = None
    
    @property
    def username(self):
        return self._username
    
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, new_email):
        if not new_email or '@' not in new_email:
            raise ValueError("Invalid email address")
        self._email = new_email
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, new_age):
        if not isinstance(new_age, int) or new_age < 0:
            raise ValueError("Age must be a non-negative integer")
        self._age = new_age
    
    @property
    def is_active(self):
        return self._is_active
    
    @property
    def login_count(self):
        return self._login_count
    
    @property
    def last_login(self):
        return self._last_login
    
    def activate(self):
        """Activate the user account."""
        self._is_active = True
    
    def deactivate(self):
        """Deactivate the user account."""
        self._is_active = False
    
    def login(self):
        """Record a user login."""
        if not self._is_active:
            raise RuntimeError("Cannot login: account is deactivated")
        
        self._login_count += 1
        self._last_login = datetime.now()
        return True
    
    def is_adult(self):
        """Check if user is 18 or older."""
        return self._age >= 18
    
    def get_account_age_days(self):
        """Get the age of the account in days."""
        return (datetime.now() - self._created_at).days
    
    def __str__(self):
        return f"User({self._username}, {self._email})"
    
    def __eq__(self, other):
        if not isinstance(other, User):
            return False
        return self._username == other._username and self._email == other._email


class PremiumUser(User):
    """A premium user with additional features."""
    
    def __init__(self, username: str, email: str, age: int, subscription_type: str = "basic"):
        super().__init__(username, email, age)
        self._subscription_type = subscription_type
        self._subscription_start = datetime.now()
        self._storage_limit = self._calculate_storage_limit()
    
    @property
    def subscription_type(self):
        return self._subscription_type
    
    @subscription_type.setter
    def subscription_type(self, new_type):
        valid_types = ["basic", "premium", "enterprise"]
        if new_type not in valid_types:
            raise ValueError(f"Invalid subscription type. Must be one of: {valid_types}")
        self._subscription_type = new_type
        self._storage_limit = self._calculate_storage_limit()
    
    @property
    def storage_limit(self):
        return self._storage_limit
    
    def _calculate_storage_limit(self):
        """Calculate storage limit based on subscription type."""
        limits = {
            "basic": 1024,      # 1GB
            "premium": 10240,   # 10GB
            "enterprise": 102400  # 100GB
        }
        return limits.get(self._subscription_type, 1024)
    
    def upgrade_subscription(self, new_type: str):
        """Upgrade subscription to a higher tier."""
        hierarchy = {"basic": 0, "premium": 1, "enterprise": 2}
        
        if new_type not in hierarchy:
            raise ValueError("Invalid subscription type")
        
        if hierarchy[new_type] <= hierarchy[self._subscription_type]:
            raise ValueError("Can only upgrade to a higher tier")
        
        self.subscription_type = new_type
        return True
    
    def get_subscription_duration_days(self):
        """Get the duration of the subscription in days."""
        return (datetime.now() - self._subscription_start).days


class UserManager:
    """A user manager class for handling multiple users."""
    
    def __init__(self):
        self._users: List[User] = []
    
    def add_user(self, user: User):
        """Add a user to the manager."""
        if not isinstance(user, User):
            raise TypeError("Must be a User instance")
        
        if self.find_user_by_username(user.username):
            raise ValueError("Username already exists")
        
        if self.find_user_by_email(user.email):
            raise ValueError("Email already exists")
        
        self._users.append(user)
        return True
    
    def remove_user(self, username: str):
        """Remove a user by username."""
        user = self.find_user_by_username(username)
        if not user:
            raise ValueError("User not found")
        
        self._users.remove(user)
        return True
    
    def find_user_by_username(self, username: str) -> Optional[User]:
        """Find a user by username."""
        for user in self._users:
            if user.username == username:
                return user
        return None
    
    def find_user_by_email(self, email: str) -> Optional[User]:
        """Find a user by email."""
        for user in self._users:
            if user.email == email:
                return user
        return None
    
    def get_active_users(self) -> List[User]:
        """Get all active users."""
        return [user for user in self._users if user.is_active]
    
    def get_inactive_users(self) -> List[User]:
        """Get all inactive users."""
        return [user for user in self._users if not user.is_active]
    
    def get_adult_users(self) -> List[User]:
        """Get all adult users (18+)."""
        return [user for user in self._users if user.is_adult()]
    
    def get_user_count(self) -> int:
        """Get the total number of users."""
        return len(self._users)
    
    def get_premium_users(self) -> List[PremiumUser]:
        """Get all premium users."""
        return [user for user in self._users if isinstance(user, PremiumUser)]
    
    def deactivate_all_users(self):
        """Deactivate all users."""
        for user in self._users:
            user.deactivate()
    
    def get_users_by_age_range(self, min_age: int, max_age: int) -> List[User]:
        """Get users within a specific age range."""
        return [user for user in self._users 
                if min_age <= user.age <= max_age]


class UserStats:
    """A class for calculating user statistics."""
    
    def __init__(self, user_manager: UserManager):
        self._user_manager = user_manager
    
    def calculate_average_age(self) -> float:
        """Calculate the average age of all users."""
        users = self._user_manager._users
        if not users:
            return 0.0
        
        total_age = sum(user.age for user in users)
        return total_age / len(users)
    
    def get_most_active_user(self) -> Optional[User]:
        """Get the user with the highest login count."""
        users = self._user_manager._users
        if not users:
            return None
        
        return max(users, key=lambda user: user.login_count)
    
    def calculate_activity_rate(self) -> float:
        """Calculate the percentage of active users."""
        total_users = self._user_manager.get_user_count()
        if total_users == 0:
            return 0.0
        
        active_users = len(self._user_manager.get_active_users())
        return (active_users / total_users) * 100