"""
Student model.
Represents student profile information linked to User account.
"""

from app import db
from datetime import datetime


class Student(db.Model):
    """
    Student model for storing student-specific information.
    
    Attributes:
        id: Unique student identifier (primary key)
        user_id: Foreign key to User model
        roll_number: Student's roll number (unique)
        first_name: Student's first name
        last_name: Student's last name
        date_of_birth: Date of birth
        phone: Contact phone number
        address: Residential address
        department_id: Foreign key to Department
        enrollment_date: Date of enrollment
        is_active: Enrollment status
        created_at: Record creation timestamp
        updated_at: Last update timestamp
    """
    
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    roll_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    date_of_birth = db.Column(db.Date)
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'))
    enrollment_date = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', back_populates='student')
    department = db.relationship('Department', back_populates='students')
    marks = db.relationship('Marks', back_populates='student', cascade='all, delete-orphan')
    attendance = db.relationship('Attendance', back_populates='student', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Student {self.roll_number}>'
    
    def to_dict(self, include_user=False):
        """Convert student object to dictionary."""
        data = {
            'id': self.id,
            'roll_number': self.roll_number,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'date_of_birth': self.date_of_birth.isoformat() if self.date_of_birth else None,
            'phone': self.phone,
            'address': self.address,
            'department_id': self.department_id,
            'is_active': self.is_active,
            'enrollment_date': self.enrollment_date.isoformat()
        }
        if include_user:
            data['user'] = self.user.to_dict()
        return data
