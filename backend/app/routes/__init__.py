"""
Routes package initialization.
Registers all API route blueprints.
"""

from flask import Blueprint

# Authentication routes
auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

# Admin routes
admin_bp = Blueprint('admin', __name__, url_prefix='/api/admin')

# Student routes
student_bp = Blueprint('student', __name__, url_prefix='/api/student')

# Import route handlers (must be after blueprint creation)
from app.routes import auth, admin, student
