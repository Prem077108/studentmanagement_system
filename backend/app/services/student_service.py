"""
Student service.
Handles business logic for student-specific operations.
"""

from app import db
from app.models import Student, Marks, Attendance, Subject, User
from datetime import datetime


class StudentService:
    """Service class for student operations."""
    
    @staticmethod
    def get_student_profile(user_id):
        """Get student profile by user ID."""
        try:
            user = User.query.get(user_id)
            if not user:
                return {'success': False, 'message': 'User not found'}
            
            student = Student.query.filter_by(user_id=user_id).first()
            if not student:
                return {'success': False, 'message': 'Student profile not found'}
            
            return {
                'success': True,
                'data': student.to_dict(include_user=True)
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def update_student_profile(user_id, data):
        """Update student profile information."""
        try:
            student = Student.query.filter_by(user_id=user_id).first()
            if not student:
                return {'success': False, 'message': 'Student profile not found'}
            
            # Only allow updating certain fields
            updatable_fields = ['phone', 'address']
            
            for field in updatable_fields:
                if field in data:
                    setattr(student, field, data[field])
            
            db.session.commit()
            
            return {
                'success': True,
                'message': 'Profile updated successfully',
                'data': student.to_dict(include_user=True)
            }
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def get_student_marks(user_id, semester=None, subject_id=None):
        """Get all marks for student."""
        try:
            student = Student.query.filter_by(user_id=user_id).first()
            if not student:
                return {'success': False, 'message': 'Student not found'}
            
            query = Marks.query.filter_by(student_id=student.id)
            
            if semester:
                query = query.filter_by(semester=semester)
            
            if subject_id:
                query = query.filter_by(subject_id=subject_id)
            
            marks = query.all()
            
            return {
                'success': True,
                'data': [m.to_dict() for m in marks]
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def get_student_mark_detail(user_id, mark_id):
        """Get specific marks record for student."""
        try:
            student = Student.query.filter_by(user_id=user_id).first()
            if not student:
                return {'success': False, 'message': 'Student not found'}
            
            mark = Marks.query.filter_by(id=mark_id, student_id=student.id).first()
            if not mark:
                return {'success': False, 'message': 'Marks record not found'}
            
            return {
                'success': True,
                'data': mark.to_dict()
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def get_student_attendance(user_id, subject_id=None, date_from=None, date_to=None):
        """Get attendance records for student."""
        try:
            student = Student.query.filter_by(user_id=user_id).first()
            if not student:
                return {'success': False, 'message': 'Student not found'}
            
            query = Attendance.query.filter_by(student_id=student.id)
            
            if subject_id:
                query = query.filter_by(subject_id=subject_id)
            
            if date_from:
                query = query.filter(Attendance.attendance_date >= date_from)
            
            if date_to:
                query = query.filter(Attendance.attendance_date <= date_to)
            
            attendance = query.all()
            
            return {
                'success': True,
                'data': [a.to_dict() for a in attendance]
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def get_student_attendance_detail(user_id, attendance_id):
        """Get specific attendance record for student."""
        try:
            student = Student.query.filter_by(user_id=user_id).first()
            if not student:
                return {'success': False, 'message': 'Student not found'}
            
            attendance = Attendance.query.filter_by(
                id=attendance_id, 
                student_id=student.id
            ).first()
            
            if not attendance:
                return {'success': False, 'message': 'Attendance record not found'}
            
            return {
                'success': True,
                'data': attendance.to_dict()
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def get_student_subjects(user_id):
        """Get all subjects enrolled for student."""
        try:
            student = Student.query.filter_by(user_id=user_id).first()
            if not student:
                return {'success': False, 'message': 'Student not found'}
            
            # Get unique subjects from marks and attendance
            subject_ids = set()
            
            marks = Marks.query.filter_by(student_id=student.id).all()
            for mark in marks:
                subject_ids.add(mark.subject_id)
            
            attendance = Attendance.query.filter_by(student_id=student.id).all()
            for att in attendance:
                subject_ids.add(att.subject_id)
            
            subjects = Subject.query.filter(Subject.id.in_(subject_ids)).all()
            
            return {
                'success': True,
                'data': [s.to_dict() for s in subjects]
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def get_attendance_summary(user_id):
        """Get attendance summary for student."""
        try:
            student = Student.query.filter_by(user_id=user_id).first()
            if not student:
                return {'success': False, 'message': 'Student not found'}
            
            attendance_records = Attendance.query.filter_by(student_id=student.id).all()
            
            # Group by subject
            summary = {}
            for record in attendance_records:
                subject_id = record.subject_id
                if subject_id not in summary:
                    summary[subject_id] = {
                        'subject_name': record.subject.name if record.subject else 'Unknown',
                        'total_classes': 0,
                        'classes_present': 0,
                        'classes_absent': 0,
                        'attendance_percentage': 0
                    }
                
                summary[subject_id]['total_classes'] += 1
                if record.is_present:
                    summary[subject_id]['classes_present'] += 1
                else:
                    summary[subject_id]['classes_absent'] += 1
            
            # Calculate percentages
            for subject_id in summary:
                total = summary[subject_id]['total_classes']
                if total > 0:
                    summary[subject_id]['attendance_percentage'] = round(
                        (summary[subject_id]['classes_present'] / total) * 100, 2
                    )
            
            return {
                'success': True,
                'data': summary
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def get_marks_summary(user_id):
        """Get marks summary for student."""
        try:
            student = Student.query.filter_by(user_id=user_id).first()
            if not student:
                return {'success': False, 'message': 'Student not found'}
            
            marks_records = Marks.query.filter_by(student_id=student.id).all()
            
            # Group by semester
            summary_by_semester = {}
            total_marks = 0
            total_obtained = 0
            
            for mark in marks_records:
                semester = mark.semester
                if semester not in summary_by_semester:
                    summary_by_semester[semester] = {
                        'total_marks': 0,
                        'marks_obtained': 0,
                        'percentage': 0,
                        'subjects': []
                    }
                
                summary_by_semester[semester]['total_marks'] += mark.total_marks
                summary_by_semester[semester]['marks_obtained'] += mark.marks_obtained
                total_marks += mark.total_marks
                total_obtained += mark.marks_obtained
                
                summary_by_semester[semester]['subjects'].append({
                    'subject_name': mark.subject.name if mark.subject else 'Unknown',
                    'marks_obtained': mark.marks_obtained,
                    'total_marks': mark.total_marks,
                    'percentage': round((mark.marks_obtained / mark.total_marks * 100), 2),
                    'grade': mark.grade
                })
            
            # Calculate percentages for each semester
            for semester in summary_by_semester:
                total = summary_by_semester[semester]['total_marks']
                if total > 0:
                    summary_by_semester[semester]['percentage'] = round(
                        (summary_by_semester[semester]['marks_obtained'] / total) * 100, 2
                    )
            
            # Calculate overall GPA (assuming grade point conversion)
            overall_percentage = 0
            if total_marks > 0:
                overall_percentage = round((total_obtained / total_marks) * 100, 2)
            
            return {
                'success': True,
                'data': {
                    'overall_percentage': overall_percentage,
                    'total_marks': total_marks,
                    'marks_obtained': total_obtained,
                    'by_semester': summary_by_semester
                }
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
