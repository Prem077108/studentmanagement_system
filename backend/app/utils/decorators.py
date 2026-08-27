"""
Custom decorators for route protection and authorization.
"""

from functools import wraps
from flask import request, jsonify
from app.services.auth_service import AuthService
from app.models import User


def token_required(f):
    """
    Decorator to verify JWT token in Authorization header.
    Extracts token from 'Authorization: Bearer <token>' header.
    Passes current_user object to route handler.
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # Check for token in Authorization header
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]  # Extract token from "Bearer <token>"
            except IndexError:
                return jsonify({'message': 'Invalid token format'}), 401
        
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        
        # Verify token
        payload = AuthService.verify_token(token)
        
        if not payload:
            return jsonify({'message': 'Invalid or expired token'}), 401
        
        # Get user from database
        current_user = User.query.get(payload['user_id'])
        
        if not current_user or not current_user.is_active:
            return jsonify({'message': 'User not found or inactive'}), 401
        
        # Pass current_user to route handler
        return f(current_user, *args, **kwargs)
    
    return decorated


def admin_required(f):
    """
    Decorator to check if current user has admin role.
    Must be used after @token_required decorator.
    """
    @wraps(f)
    def decorated(current_user, *args, **kwargs):
        if current_user.role != 'admin':
            return jsonify({'message': 'Admin privileges required'}), 403
        
        return f(current_user, *args, **kwargs)
    
    return decorated


def student_required(f):
    """
    Decorator to check if current user has student role.
    Must be used after @token_required decorator.
    """
    @wraps(f)
    def decorated(current_user, *args, **kwargs):
        if current_user.role != 'student':
            return jsonify({'message': 'Student access required'}), 403
        
        return f(current_user, *args, **kwargs)
    
    return decorated
