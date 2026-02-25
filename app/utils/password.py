"""
Password utilities for password management
"""
import re
import secrets
import string
from typing import Optional, List
from enum import Enum


class PasswordStrength(Enum):
    """Password strength levels"""
    WEAK = "weak"
    MEDIUM = "medium"
    STRONG = "strong"
    VERY_STRONG = "very_strong"


class PasswordValidator:
    """Password validation utility"""

    # Default password requirements
    MIN_LENGTH = 8
    MAX_LENGTH = 128
    REQUIRE_UPPERCASE = True
    REQUIRE_LOWERCASE = True
    REQUIRE_DIGITS = True
    REQUIRE_SPECIAL = True
    SPECIAL_CHARS = "!@#$%^&*()_+-=[]{}|;:,.<>?"

    @classmethod
    def validate(
        cls,
        password: str,
        min_length: Optional[int] = None,
        max_length: Optional[int] = None,
        require_uppercase: Optional[bool] = None,
        require_lowercase: Optional[bool] = None,
        require_digits: Optional[bool] = None,
        require_special: Optional[bool] = None,
        special_chars: Optional[str] = None
    ) -> tuple[bool, List[str]]:
        """
        Validate password against requirements

        Args:
            password: Password to validate
            min_length: Minimum password length
            max_length: Maximum password length
            require_uppercase: Require uppercase letters
            require_lowercase: Require lowercase letters
            require_digits: Require digits
            require_special: Require special characters
            special_chars: Custom special characters

        Returns:
            Tuple of (is_valid, error_messages)
        """
        errors = []

        # Use class defaults if not specified
        min_length = min_length or cls.MIN_LENGTH
        max_length = max_length or cls.MAX_LENGTH
        require_uppercase = require_uppercase if require_uppercase is not None else cls.REQUIRE_UPPERCASE
        require_lowercase = require_lowercase if require_lowercase is not None else cls.REQUIRE_LOWERCASE
        require_digits = require_digits if require_digits is not None else cls.REQUIRE_DIGITS
        require_special = require_special if require_special is not None else cls.REQUIRE_SPECIAL
        special_chars = special_chars or cls.SPECIAL_CHARS

        # Check length
        if len(password) < min_length:
            errors.append(f"Password must be at least {min_length} characters long")

        if len(password) > max_length:
            errors.append(f"Password must not exceed {max_length} characters")

        # Check uppercase
        if require_uppercase and not re.search(r'[A-Z]', password):
            errors.append("Password must contain at least one uppercase letter")

        # Check lowercase
        if require_lowercase and not re.search(r'[a-z]', password):
            errors.append("Password must contain at least one lowercase letter")

        # Check digits
        if require_digits and not re.search(r'\d', password):
            errors.append("Password must contain at least one digit")

        # Check special characters
        if require_special and not re.search(f'[{re.escape(special_chars)}]', password):
            errors.append(f"Password must contain at least one special character ({special_chars})")

        return len(errors) == 0, errors

    @classmethod
    def check_strength(cls, password: str) -> PasswordStrength:
        """
        Check password strength

        Args:
            password: Password to check

        Returns:
            PasswordStrength enum value
        """
        score = 0

        # Length score
        if len(password) >= 8:
            score += 1
        if len(password) >= 12:
            score += 1
        if len(password) >= 16:
            score += 1

        # Character variety score
        if re.search(r'[a-z]', password):
            score += 1
        if re.search(r'[A-Z]', password):
            score += 1
        if re.search(r'\d', password):
            score += 1
        if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            score += 1

        # Determine strength
        if score < 3:
            return PasswordStrength.WEAK
        elif score < 5:
            return PasswordStrength.MEDIUM
        elif score < 7:
            return PasswordStrength.STRONG
        else:
            return PasswordStrength.VERY_STRONG


class PasswordGenerator:
    """Password generation utility"""

    @staticmethod
    def generate(
        length: int = 12,
        use_uppercase: bool = True,
        use_lowercase: bool = True,
        use_digits: bool = True,
        use_special: bool = True,
        special_chars: Optional[str] = None
    ) -> str:
        """
        Generate a random password

        Args:
            length: Password length
            use_uppercase: Include uppercase letters
            use_lowercase: Include lowercase letters
            use_digits: Include digits
            use_special: Include special characters
            special_chars: Custom special characters

        Returns:
            Generated password
        """
        chars = ""

        if use_lowercase:
            chars += string.ascii_lowercase
        if use_uppercase:
            chars += string.ascii_uppercase
        if use_digits:
            chars += string.digits
        if use_special:
            chars += special_chars or "!@#$%^&*()_+-=[]{}|;:,.<>?"

        if not chars:
            raise ValueError("At least one character type must be selected")

        # Generate password using cryptographically secure random generator
        password = ''.join(secrets.choice(chars) for _ in range(length))

        # Ensure password contains at least one character from each selected type
        if use_lowercase and not re.search(r'[a-z]', password):
            password = PasswordGenerator._ensure_char_type(password, string.ascii_lowercase)
        if use_uppercase and not re.search(r'[A-Z]', password):
            password = PasswordGenerator._ensure_char_type(password, string.ascii_uppercase)
        if use_digits and not re.search(r'\d', password):
            password = PasswordGenerator._ensure_char_type(password, string.digits)
        if use_special and not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            password = PasswordGenerator._ensure_char_type(password, special_chars or "!@#$%^&*()_+-=[]{}|;:,.<>?")

        return password

    @staticmethod
    def _ensure_char_type(password: str, chars: str) -> str:
        """Ensure password contains at least one character from the given type"""
        if not password:
            return secrets.choice(chars)

        # Replace a random character with one from the required type
        index = secrets.randbelow(len(password))
        return password[:index] + secrets.choice(chars) + password[index + 1:]


class PasswordManager:
    """High-level password management utility"""

    validator = PasswordValidator()
    generator = PasswordGenerator()

    @classmethod
    def generate_secure_password(cls, min_strength: PasswordStrength = PasswordStrength.STRONG) -> str:
        """
        Generate a secure password with minimum strength

        Args:
            min_strength: Minimum password strength required

        Returns:
            Generated password
        """
        while True:
            password = cls.generator.generate(
                length=16,
                use_uppercase=True,
                use_lowercase=True,
                use_digits=True,
                use_special=True
            )
            if cls.validator.check_strength(password).value >= min_strength.value:
                return password

    @classmethod
    def validate_and_generate(
        cls,
        password: str,
        min_strength: PasswordStrength = PasswordStrength.MEDIUM
    ) -> tuple[bool, str, Optional[str]]:
        """
        Validate password and generate a new one if needed

        Args:
            password: Password to validate
            min_strength: Minimum password strength required

        Returns:
            Tuple of (is_valid, message, new_password)
        """
        is_valid, errors = cls.validator.validate(password)

        if not is_valid:
            return False, "Password does not meet requirements", None

        strength = cls.validator.check_strength(password)

        if strength.value < min_strength.value:
            new_password = cls.generate_secure_password(min_strength)
            return False, f"Password is too weak ({strength.value})", new_password

        return True, "Password is valid", None
