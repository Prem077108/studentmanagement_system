"""
Authentication service.
Handles user authentication and JWT token generation.
"""

from werkzeug.security import generate_password_hash, check_password_hash
import jwt
from datetime import datetime, timedelta
from flask import current_app
from app import db
from app.models import User


class AuthService:
    """Service class for authentication operations."""
    
    @staticmethod
    def register(email, password, role='student'):
        """
        Register a new user.
        
        Args:
            email: User email
            password: User password (will be hashed)
            role: User role ('admin' or 'student')
        
        Returns:
            Dictionary with success status and data
        """
        try:
            # Check if user already exists
            existing_user = User.query.filter_by(email=email).first()
            if existing_user:
                return {
                    'success': False,
                    'message': 'User already exists with this email'
                }
            
            # Create new user with hashed password
            hashed_password = generate_password_hash(password)
            new_user = User(
                email=email,
                password=hashed_password,
                role=role,
                is_active=True
            )
            
            db.session.add(new_user)
            db.session.commit()
            
            return {
                'success': True,
                'message': 'User registered successfully',
                'data': new_user.to_dict()
            }
        
        except Exception as e:
            db.session.rollback()
            return {
                'success': False,
                'message': f'Registration error: {str(e)}'
            }
    
    @staticmethod
    def login(email, password):
        """
        Authenticate user and generate JWT token.
        
        Args:
            email: User email
            password: User password (will be verified against hash)
        
        Returns:
            Dictionary with success status and JWT token
        """
        try:
            # Find user by email
            user = User.query.filter_by(email=email).first()
            
            if not user or not check_password_hash(user.password, password):
                return {
                    'success': False,
                    'message': 'Invalid email or password'
                }
            
            if not user.is_active:
                return {
                    'success': False,
                    'message': 'Account is inactive'
                }
            
            # Generate JWT token
            token = AuthService.generate_token(user)
            
            return {
                'success': True,
                'message': 'Login successful',
                'data': {
                    'token': token,
                    'user': user.to_dict()
                }
            }
        
        except Exception as e:
            return {
                'success': False,
                'message': f'Login error: {str(e)}'
            }
    
    @staticmethod
    def generate_token(user):
        """
        Generate JWT token for user.
        
        Args:
            user: User object
        
        Returns:
            JWT token string
        """
        payload = {
            'user_id': user.id,
            'email': user.email,
            'role': user.role,
            'exp': datetime.utcnow() + timedelta(hours=24),
            'iat': datetime.utcnow()
        }
        
        token = jwt.encode(
            payload,
            current_app.config['JWT_SECRET_KEY'],
            algorithm='HS256'
        )
        
        return token
    
    @staticmethod
    def verify_token(token):
        """
        Verify JWT token and extract user information.
        
        Args:
            token: JWT token string
        
        Returns:
            Decoded token payload or None if invalid
        """
        try:
            payload = jwt.decode(
                token,
                current_app.config['JWT_SECRET_KEY'],
                algorithms=['HS256']
            )
            return payload
        
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None
    
    @staticmethod
    def change_password(user_id, old_password, new_password):
        """
        Change user password.
        
        Args:
            user_id: User ID
            old_password: Current password
            new_password: New password
        
        Returns:
            Dictionary with success status
        """
        try:
            user = User.query.get(user_id)
            
            if not user:
                return {
                    'success': False,
                    'message': 'User not found'
                }
            
            if not check_password_hash(user.password, old_password):
                return {
                    'success': False,
                    'message': 'Old password is incorrect'
                }
            
            user.password = generate_password_hash(new_password)
            db.session.commit()
            
            return {
                'success': True,
                'message': 'Password changed successfully'
            }
        
        except Exception as e:
            db.session.rollback()
            return {
                'success': False,
                'message': f'Error changing password: {str(e)}'
            }
