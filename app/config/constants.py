"""
Application constants
"""

# User roles
class UserRole:
    """User role constants"""
    USER = "user"
    ADMIN = "admin"
    SUPERUSER = "superuser"


# User status
class UserStatus:
    """User status constants"""
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"


# Error messages
class ErrorMessage:
    """Common error messages"""
    INVALID_CREDENTIALS = "Invalid username or password"
    USER_NOT_FOUND = "User not found"
    USER_ALREADY_EXISTS = "User already exists"
    EMAIL_ALREADY_REGISTERED = "Email already registered"
    USERNAME_TAKEN = "Username already taken"
    INACTIVE_USER = "Inactive user"
    INSUFFICIENT_PERMISSIONS = "Insufficient permissions"
    INVALID_TOKEN = "Invalid token"
    EXPIRED_TOKEN = "Token has expired"


# Response messages
class ResponseMessage:
    """Common response messages"""
    SUCCESS = "Operation successful"
    CREATED = "Resource created successfully"
    UPDATED = "Resource updated successfully"
    DELETED = "Resource deleted successfully"
    LOGIN_SUCCESS = "Login successful"
    LOGOUT_SUCCESS = "Logout successful"
