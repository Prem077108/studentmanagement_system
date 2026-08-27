"""
Admin service.
Handles business logic for admin operations (student, department, subject, marks, attendance management).
"""

from app import db
from app.models import (
    User, Student, Department, Subject, Marks, Attendance
)
from app.services.auth_service import AuthService
from werkzeug.security import generate_password_hash
from datetime import datetime


class AdminService:
    """Service class for admin operations."""
    
    # ==================== STUDENT MANAGEMENT ====================
    
    @staticmethod
    def get_all_students(page=1, per_page=10, search='', department_id=None):
        """Get all students with pagination and filtering."""
        try:
            query = Student.query
            
            # Filter by search term
            if search:
                query = query.filter(
                    (Student.first_name.ilike(f'%{search}%')) |
                    (Student.last_name.ilike(f'%{search}%')) |
                    (Student.roll_number.ilike(f'%{search}%'))
                )
            
            # Filter by department
            if department_id:
                query = query.filter_by(department_id=department_id)
            
            # Paginate results
            paginated = query.paginate(page=page, per_page=per_page)
            
            students = [s.to_dict(include_user=True) for s in paginated.items]
            
            return {
                'success': True,
                'data': students,
                'pagination': {
                    'page': page,
                    'per_page': per_page,
                    'total': paginated.total,
                    'pages': paginated.pages
                }
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def get_student_by_id(student_id):
        """Get student by ID."""
        try:
            student = Student.query.get(student_id)
            if not student:
                return {'success': False, 'message': 'Student not found'}
            
            return {
                'success': True,
                'data': student.to_dict(include_user=True)
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def create_student(data):
        """Create new student with user account."""
        try:
            # Validate required fields
            required_fields = ['email', 'password', 'roll_number', 'first_name', 'last_name']
            if not all(field in data for field in required_fields):
                return {'success': False, 'message': 'Missing required fields'}
            
            # Check if roll number already exists
            existing = Student.query.filter_by(roll_number=data['roll_number']).first()
            if existing:
                return {'success': False, 'message': 'Roll number already exists'}
            
            # Create user account
            user_result = AuthService.register(data['email'], data['password'], 'student')
            if not user_result['success']:
                return user_result
            
            user = User.query.filter_by(email=data['email']).first()
            
            # Create student profile
            student = Student(
                user_id=user.id,
                roll_number=data['roll_number'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                date_of_birth=data.get('date_of_birth'),
                phone=data.get('phone'),
                address=data.get('address'),
                department_id=data.get('department_id')
            )
            
            db.session.add(student)
            db.session.commit()
            
            return {
                'success': True,
                'message': 'Student created successfully',
                'data': student.to_dict(include_user=True)
            }
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def update_student(student_id, data):
        """Update student information."""
        try:
            student = Student.query.get(student_id)
            if not student:
                return {'success': False, 'message': 'Student not found'}
            
            # Update allowed fields
            updatable_fields = ['first_name', 'last_name', 'phone', 'address', 
                               'date_of_birth', 'department_id', 'is_active']
            
            for field in updatable_fields:
                if field in data:
                    setattr(student, field, data[field])
            
            db.session.commit()
            
            return {
                'success': True,
                'message': 'Student updated successfully',
                'data': student.to_dict(include_user=True)
            }
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def delete_student(student_id):
        """Delete student and associated user account."""
        try:
            student = Student.query.get(student_id)
            if not student:
                return {'success': False, 'message': 'Student not found'}
            
            user_id = student.user_id
            
            # Delete student (cascade will handle related records)
            db.session.delete(student)
            
            # Delete associated user
            user = User.query.get(user_id)
            if user:
                db.session.delete(user)
            
            db.session.commit()
            
            return {'success': True, 'message': 'Student deleted successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    # ==================== DEPARTMENT MANAGEMENT ====================
    
    @staticmethod
    def get_all_departments():
        """Get all departments."""
        try:
            departments = Department.query.all()
            return {
                'success': True,
                'data': [d.to_dict() for d in departments]
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def get_department_by_id(dept_id):
        """Get department by ID."""
        try:
            dept = Department.query.get(dept_id)
            if not dept:
                return {'success': False, 'message': 'Department not found'}
            return {'success': True, 'data': dept.to_dict()}
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def create_department(data):
        """Create new department."""
        try:
            required_fields = ['name', 'code']
            if not all(field in data for field in required_fields):
                return {'success': False, 'message': 'Missing required fields'}
            
            # Check if department name or code already exists
            existing = Department.query.filter(
                (Department.name == data['name']) | (Department.code == data['code'])
            ).first()
            
            if existing:
                return {'success': False, 'message': 'Department name or code already exists'}
            
            dept = Department(
                name=data['name'],
                code=data['code'],
                description=data.get('description'),
                head_name=data.get('head_name')
            )
            
            db.session.add(dept)
            db.session.commit()
            
            return {
                'success': True,
                'message': 'Department created successfully',
                'data': dept.to_dict()
            }
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def update_department(dept_id, data):
        """Update department information."""
        try:
            dept = Department.query.get(dept_id)
            if not dept:
                return {'success': False, 'message': 'Department not found'}
            
            updatable_fields = ['name', 'code', 'description', 'head_name', 'is_active']
            for field in updatable_fields:
                if field in data:
                    setattr(dept, field, data[field])
            
            db.session.commit()
            
            return {
                'success': True,
                'message': 'Department updated successfully',
                'data': dept.to_dict()
            }
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def delete_department(dept_id):
        """Delete department."""
        try:
            dept = Department.query.get(dept_id)
            if not dept:
                return {'success': False, 'message': 'Department not found'}
            
            db.session.delete(dept)
            db.session.commit()
            
            return {'success': True, 'message': 'Department deleted successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    # ==================== SUBJECT MANAGEMENT ====================
    
    @staticmethod
    def get_all_subjects(department_id=None):
        """Get all subjects with optional department filtering."""
        try:
            query = Subject.query
            
            if department_id:
                query = query.filter_by(department_id=department_id)
            
            subjects = query.all()
            return {
                'success': True,
                'data': [s.to_dict() for s in subjects]
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def get_subject_by_id(subject_id):
        """Get subject by ID."""
        try:
            subject = Subject.query.get(subject_id)
            if not subject:
                return {'success': False, 'message': 'Subject not found'}
            return {'success': True, 'data': subject.to_dict()}
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def create_subject(data):
        """Create new subject."""
        try:
            required_fields = ['name', 'code', 'department_id']
            if not all(field in data for field in required_fields):
                return {'success': False, 'message': 'Missing required fields'}
            
            # Check if subject code already exists
            existing = Subject.query.filter_by(code=data['code']).first()
            if existing:
                return {'success': False, 'message': 'Subject code already exists'}
            
            subject = Subject(
                name=data['name'],
                code=data['code'],
                credits=data.get('credits', 3),
                department_id=data['department_id'],
                description=data.get('description')
            )
            
            db.session.add(subject)
            db.session.commit()
            
            return {
                'success': True,
                'message': 'Subject created successfully',
                'data': subject.to_dict()
            }
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def update_subject(subject_id, data):
        """Update subject information."""
        try:
            subject = Subject.query.get(subject_id)
            if not subject:
                return {'success': False, 'message': 'Subject not found'}
            
            updatable_fields = ['name', 'code', 'credits', 'department_id', 'description', 'is_active']
            for field in updatable_fields:
                if field in data:
                    setattr(subject, field, data[field])
            
            db.session.commit()
            
            return {
                'success': True,
                'message': 'Subject updated successfully',
                'data': subject.to_dict()
            }
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def delete_subject(subject_id):
        """Delete subject."""
        try:
            subject = Subject.query.get(subject_id)
            if not subject:
                return {'success': False, 'message': 'Subject not found'}
            
            db.session.delete(subject)
            db.session.commit()
            
            return {'success': True, 'message': 'Subject deleted successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    # ==================== MARKS MANAGEMENT ====================
    
    @staticmethod
    def get_all_marks(student_id=None, subject_id=None, semester=None):
        """Get all marks records with optional filtering."""
        try:
            query = Marks.query
            
            if student_id:
                query = query.filter_by(student_id=student_id)
            if subject_id:
                query = query.filter_by(subject_id=subject_id)
            if semester:
                query = query.filter_by(semester=semester)
            
            marks = query.all()
            return {
                'success': True,
                'data': [m.to_dict() for m in marks]
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def get_mark_by_id(mark_id):
        """Get marks record by ID."""
        try:
            mark = Marks.query.get(mark_id)
            if not mark:
                return {'success': False, 'message': 'Marks record not found'}
            return {'success': True, 'data': mark.to_dict()}
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def create_mark(data):
        """Create new marks record."""
        try:
            required_fields = ['student_id', 'subject_id', 'semester', 'marks_obtained']
            if not all(field in data for field in required_fields):
                return {'success': False, 'message': 'Missing required fields'}
            
            # Verify student and subject exist
            student = Student.query.get(data['student_id'])
            subject = Subject.query.get(data['subject_id'])
            
            if not student or not subject:
                return {'success': False, 'message': 'Student or Subject not found'}
            
            mark = Marks(
                student_id=data['student_id'],
                subject_id=data['subject_id'],
                semester=data['semester'],
                marks_obtained=data['marks_obtained'],
                total_marks=data.get('total_marks', 100.0),
                grade=data.get('grade'),
                is_passed=data.get('is_passed', True)
            )
            
            db.session.add(mark)
            db.session.commit()
            
            return {
                'success': True,
                'message': 'Marks record created successfully',
                'data': mark.to_dict()
            }
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def update_mark(mark_id, data):
        """Update marks record."""
        try:
            mark = Marks.query.get(mark_id)
            if not mark:
                return {'success': False, 'message': 'Marks record not found'}
            
            updatable_fields = ['marks_obtained', 'total_marks', 'grade', 'is_passed']
            for field in updatable_fields:
                if field in data:
                    setattr(mark, field, data[field])
            
            db.session.commit()
            
            return {
                'success': True,
                'message': 'Marks record updated successfully',
                'data': mark.to_dict()
            }
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def delete_mark(mark_id):
        """Delete marks record."""
        try:
            mark = Marks.query.get(mark_id)
            if not mark:
                return {'success': False, 'message': 'Marks record not found'}
            
            db.session.delete(mark)
            db.session.commit()
            
            return {'success': True, 'message': 'Marks record deleted successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    # ==================== ATTENDANCE MANAGEMENT ====================
    
    @staticmethod
    def get_all_attendance(student_id=None, subject_id=None, date=None):
        """Get all attendance records with optional filtering."""
        try:
            query = Attendance.query
            
            if student_id:
                query = query.filter_by(student_id=student_id)
            if subject_id:
                query = query.filter_by(subject_id=subject_id)
            if date:
                query = query.filter_by(attendance_date=date)
            
            attendance = query.all()
            return {
                'success': True,
                'data': [a.to_dict() for a in attendance]
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def get_attendance_by_id(attendance_id):
        """Get attendance record by ID."""
        try:
            attendance = Attendance.query.get(attendance_id)
            if not attendance:
                return {'success': False, 'message': 'Attendance record not found'}
            return {'success': True, 'data': attendance.to_dict()}
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def create_attendance(data):
        """Create new attendance record."""
        try:
            required_fields = ['student_id', 'subject_id', 'attendance_date']
            if not all(field in data for field in required_fields):
                return {'success': False, 'message': 'Missing required fields'}
            
            # Verify student and subject exist
            student = Student.query.get(data['student_id'])
            subject = Subject.query.get(data['subject_id'])
            
            if not student or not subject:
                return {'success': False, 'message': 'Student or Subject not found'}
            
            attendance = Attendance(
                student_id=data['student_id'],
                subject_id=data['subject_id'],
                attendance_date=data['attendance_date'],
                is_present=data.get('is_present', True),
                remarks=data.get('remarks')
            )
            
            db.session.add(attendance)
            db.session.commit()
            
            return {
                'success': True,
                'message': 'Attendance record created successfully',
                'data': attendance.to_dict()
            }
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def update_attendance(attendance_id, data):
        """Update attendance record."""
        try:
            attendance = Attendance.query.get(attendance_id)
            if not attendance:
                return {'success': False, 'message': 'Attendance record not found'}
            
            updatable_fields = ['is_present', 'remarks', 'attendance_date']
            for field in updatable_fields:
                if field in data:
                    setattr(attendance, field, data[field])
            
            db.session.commit()
            
            return {
                'success': True,
                'message': 'Attendance record updated successfully',
                'data': attendance.to_dict()
            }
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    @staticmethod
    def delete_attendance(attendance_id):
        """Delete attendance record."""
        try:
            attendance = Attendance.query.get(attendance_id)
            if not attendance:
                return {'success': False, 'message': 'Attendance record not found'}
            
            db.session.delete(attendance)
            db.session.commit()
            
            return {'success': True, 'message': 'Attendance record deleted successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
    
    # ==================== DASHBOARD ====================
    
    @staticmethod
    def get_dashboard_stats():
        """Get dashboard statistics."""
        try:
            total_students = Student.query.count()
            total_departments = Department.query.count()
            total_subjects = Subject.query.count()
            active_students = Student.query.filter_by(is_active=True).count()
            
            return {
                'success': True,
                'data': {
                    'total_students': total_students,
                    'active_students': active_students,
                    'total_departments': total_departments,
                    'total_subjects': total_subjects
                }
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
