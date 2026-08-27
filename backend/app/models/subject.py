"""
Subject model.
Represents academic subjects/courses offered.
"""

from app import db
from datetime import datetime


class Subject(db.Model):
    """
    Subject model for storing subject/course information.
    
    Attributes:
        id: Unique subject identifier (primary key)
        name: Subject name
        code: Subject code (unique)
        credits: Credit hours
        department_id: Foreign key to Department
        description: Subject description
        is_active: Subject status
        created_at: Record creation timestamp
        updated_at: Last update timestamp
    """
    
    __tablename__ = 'subjects'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    code = db.Column(db.String(20), unique=True, nullable=False, index=True)
    credits = db.Column(db.Integer, default=3)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=False)
    description = db.Column(db.Text)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    department = db.relationship('Department', back_populates='subjects')
    marks = db.relationship('Marks', back_populates='subject', cascade='all, delete-orphan')
    attendance = db.relationship('Attendance', back_populates='subject', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Subject {self.code}>'
    
    def to_dict(self):
        """Convert subject object to dictionary."""
        return {
            'id': self.id,
            'name': self.name,
            'code': self.code,
            'credits': self.credits,
            'department_id': self.department_id,
            'description': self.description,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat()
        }
