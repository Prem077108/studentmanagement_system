"""
Department model.
Represents academic departments in the institution.
"""

from app import db
from datetime import datetime


class Department(db.Model):
    """
    Department model for storing department information.
    
    Attributes:
        id: Unique department identifier (primary key)
        name: Department name (unique)
        code: Department code (unique)
        description: Department description
        head_name: Name of department head
        is_active: Department status
        created_at: Record creation timestamp
        updated_at: Last update timestamp
    """
    
    __tablename__ = 'departments'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False, index=True)
    code = db.Column(db.String(20), unique=True, nullable=False)
    description = db.Column(db.Text)
    head_name = db.Column(db.String(100))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    students = db.relationship('Student', back_populates='department', cascade='all, delete-orphan')
    subjects = db.relationship('Subject', back_populates='department', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Department {self.name}>'
    
    def to_dict(self):
        """Convert department object to dictionary."""
        return {
            'id': self.id,
            'name': self.name,
            'code': self.code,
            'description': self.description,
            'head_name': self.head_name,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat()
        }
