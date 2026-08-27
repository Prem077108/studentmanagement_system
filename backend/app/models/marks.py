"""
Marks model.
Represents student grades/marks for subjects.
"""

from app import db
from datetime import datetime


class Marks(db.Model):
    """
    Marks model for storing student subject grades.
    
    Attributes:
        id: Unique marks record identifier (primary key)
        student_id: Foreign key to Student
        subject_id: Foreign key to Subject
        semester: Semester (1, 2, etc.)
        marks_obtained: Marks obtained by student
        total_marks: Total marks for subject
        grade: Letter grade (A, B, C, etc.)
        is_passed: Pass/Fail status
        created_at: Record creation timestamp
        updated_at: Last update timestamp
    """
    
    __tablename__ = 'marks'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False, index=True)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'), nullable=False)
    semester = db.Column(db.Integer, nullable=False)
    marks_obtained = db.Column(db.Float, nullable=False)
    total_marks = db.Column(db.Float, default=100.0)
    grade = db.Column(db.String(2))  # A, B, C, D, F
    is_passed = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    student = db.relationship('Student', back_populates='marks')
    subject = db.relationship('Subject', back_populates='marks')
    
    def __repr__(self):
        return f'<Marks Student:{self.student_id} Subject:{self.subject_id}>'
    
    def to_dict(self):
        """Convert marks object to dictionary."""
        return {
            'id': self.id,
            'student_id': self.student_id,
            'subject_id': self.subject_id,
            'subject_name': self.subject.name if self.subject else None,
            'semester': self.semester,
            'marks_obtained': self.marks_obtained,
            'total_marks': self.total_marks,
            'percentage': round((self.marks_obtained / self.total_marks * 100), 2) if self.total_marks else 0,
            'grade': self.grade,
            'is_passed': self.is_passed,
            'created_at': self.created_at.isoformat()
        }
