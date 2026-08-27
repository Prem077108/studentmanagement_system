"""
Models package initialization.
Imports all model classes for easier access.
"""

from app.models.user import User
from app.models.student import Student
from app.models.department import Department
from app.models.subject import Subject
from app.models.marks import Marks
from app.models.attendance import Attendance

__all__ = ['User', 'Student', 'Department', 'Subject', 'Marks', 'Attendance']
