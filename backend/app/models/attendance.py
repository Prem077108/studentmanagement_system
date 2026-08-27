"""
Attendance model.
Represents student attendance records for subjects.
"""

from app import db
from datetime import datetime


class Attendance(db.Model):
    """
    Attendance model for storing student attendance records.
    
    Attributes:
        id: Unique attendance record identifier (primary key)
        student_id: Foreign key to Student
        subject_id: Foreign key to Subject
        attendance_date: Date of attendance record
        is_present: Attendance status (present/absent)
        remarks: Additional remarks
        created_at: Record creation timestamp
        updated_at: Last update timestamp
    """
    
    __tablename__ = 'attendance'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False, index=True)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'), nullable=False)
    attendance_date = db.Column(db.Date, nullable=False, index=True)
    is_present = db.Column(db.Boolean, default=True)  # True = present, False = absent
    remarks = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    student = db.relationship('Student', back_populates='attendance')
    subject = db.relationship('Subject', back_populates='attendance')
    
    def __repr__(self):
        return f'<Attendance Student:{self.student_id} Date:{self.attendance_date}>'
    
    def to_dict(self):
        """Convert attendance object to dictionary."""
        return {
            'id': self.id,
            'student_id': self.student_id,
            'subject_id': self.subject_id,
            'subject_name': self.subject.name if self.subject else None,
            'attendance_date': self.attendance_date.isoformat(),
            'is_present': self.is_present,
            'remarks': self.remarks,
            'created_at': self.created_at.isoformat()
        }
