"""
Input validation utilities.
Contains functions to validate user input data.
"""

import re
from datetime import datetime


def validate_email(email):
    """
    Validate email format.
    
    Args:
        email: Email string to validate
    
    Returns:
        True if valid email format, False otherwise
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_password(password):
    """
    Validate password strength.
    Requirements:
    - Minimum 6 characters
    
    Args:
        password: Password string to validate
    
    Returns:
        True if password meets requirements, False otherwise
    """
    if not password or len(password) < 6:
        return False
    return True


def validate_date(date_string, format='%Y-%m-%d'):
    """
    Validate date format.
    
    Args:
        date_string: Date string to validate
        format: Expected date format
    
    Returns:
        True if valid date, False otherwise
    """
    try:
        datetime.strptime(date_string, format)
        return True
    except ValueError:
        return False


def validate_roll_number(roll_number):
    """
    Validate roll number format.
    
    Args:
        roll_number: Roll number to validate
    
    Returns:
        True if valid format, False otherwise
    """
    if not roll_number or len(roll_number) < 3:
        return False
    return True


def validate_phone(phone):
    """
    Validate phone number format.
    
    Args:
        phone: Phone number to validate
    
    Returns:
        True if valid format, False otherwise
    """
    pattern = r'^[0-9\-\+\(\)\s]{10,}$'
    return re.match(pattern, phone) is not None if phone else True  # Optional field


def validate_positive_number(value):
    """
    Validate that value is a positive number.
    
    Args:
        value: Value to validate
    
    Returns:
        True if positive number, False otherwise
    """
    try:
        num = float(value)
        return num > 0
    except (ValueError, TypeError):
        return False
