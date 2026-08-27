"""
Authentication routes.
Handles user login, logout, and registration endpoints.
"""

from flask import request, jsonify
from app.routes import auth_bp
from app.services.auth_service import AuthService
from app.utils.validators import validate_email, validate_password
from app.utils.decorators import token_required


@auth_bp.route('/login', methods=['POST'])
def login():
    """
    User login endpoint.
    Expects JSON: {"email": "user@example.com", "password": "password"}
    Returns: JWT token on successful login
    """
    data = request.get_json()
    
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'message': 'Email and password required'}), 400
    
    if not validate_email(data['email']):
        return jsonify({'message': 'Invalid email format'}), 400
    
    result = AuthService.login(data['email'], data['password'])
    
    if not result['success']:
        return jsonify({'message': result['message']}), 401
    
    return jsonify(result['data']), 200


@auth_bp.route('/register', methods=['POST'])
def register():
    """
    User registration endpoint.
    Expects JSON: {"email": "user@example.com", "password": "password", "role": "student"}
    Returns: Success message with user details
    """
    data = request.get_json()
    
    required_fields = ['email', 'password']
    if not all(field in data for field in required_fields):
        return jsonify({'message': 'Email and password required'}), 400
    
    if not validate_email(data['email']):
        return jsonify({'message': 'Invalid email format'}), 400
    
    if not validate_password(data['password']):
        return jsonify({'message': 'Password must be at least 6 characters'}), 400
    
    result = AuthService.register(data['email'], data['password'], data.get('role', 'student'))
    
    if not result['success']:
        return jsonify({'message': result['message']}), 400
    
    return jsonify(result['data']), 201


@auth_bp.route('/logout', methods=['POST'])
@token_required
def logout(current_user):
    """
    User logout endpoint.
    Requires: JWT token in Authorization header
    Returns: Success message
    """
    return jsonify({'message': 'Logged out successfully'}), 200


@auth_bp.route('/me', methods=['GET'])
@token_required
def get_current_user(current_user):
    """
    Get current user details endpoint.
    Requires: JWT token in Authorization header
    Returns: Current user information
    """
    return jsonify({
        'message': 'User details retrieved',
        'data': current_user.to_dict()
    }), 200
