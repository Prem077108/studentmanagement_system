"""
Admin routes.
Handles admin-only endpoints for managing students, departments, subjects, marks, and attendance.
"""

from flask import request, jsonify
from app.routes import admin_bp
from app.services.admin_service import AdminService
from app.utils.decorators import token_required, admin_required


# ==================== STUDENT MANAGEMENT ====================

@admin_bp.route('/students', methods=['GET'])
@token_required
@admin_required
def get_all_students(current_user):
    """
    Get all students with pagination and filtering.
    Query params: page, per_page, search, department_id, is_active
    Returns: List of students
    """
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    search = request.args.get('search', '')
    department_id = request.args.get('department_id', None, type=int)
    
    result = AdminService.get_all_students(page, per_page, search, department_id)
    return jsonify(result), 200 if result.get('success') else 400


@admin_bp.route('/students/<int:student_id>', methods=['GET'])
@token_required
@admin_required
def get_student(current_user, student_id):
    """
    Get specific student details.
    Returns: Student information
    """
    result = AdminService.get_student_by_id(student_id)
    return jsonify(result), 200 if result.get('success') else 404


@admin_bp.route('/students', methods=['POST'])
@token_required
@admin_required
def create_student(current_user):
    """
    Create new student account and profile.
    Expects: email, password, roll_number, first_name, last_name, etc.
    Returns: Created student details
    """
    data = request.get_json()
    result = AdminService.create_student(data)
    return jsonify(result), 201 if result.get('success') else 400


@admin_bp.route('/students/<int:student_id>', methods=['PUT'])
@token_required
@admin_required
def update_student(current_user, student_id):
    """
    Update student information.
    Expects: Partial student details to update
    Returns: Updated student information
    """
    data = request.get_json()
    result = AdminService.update_student(student_id, data)
    return jsonify(result), 200 if result.get('success') else 400


@admin_bp.route('/students/<int:student_id>', methods=['DELETE'])
@token_required
@admin_required
def delete_student(current_user, student_id):
    """
    Delete student account and profile.
    Returns: Success message
    """
    result = AdminService.delete_student(student_id)
    return jsonify(result), 200 if result.get('success') else 400


# ==================== DEPARTMENT MANAGEMENT ====================

@admin_bp.route('/departments', methods=['GET'])
@token_required
@admin_required
def get_all_departments(current_user):
    """
    Get all departments.
    Returns: List of departments
    """
    result = AdminService.get_all_departments()
    return jsonify(result), 200


@admin_bp.route('/departments/<int:dept_id>', methods=['GET'])
@token_required
@admin_required
def get_department(current_user, dept_id):
    """
    Get specific department details.
    Returns: Department information
    """
    result = AdminService.get_department_by_id(dept_id)
    return jsonify(result), 200 if result.get('success') else 404


@admin_bp.route('/departments', methods=['POST'])
@token_required
@admin_required
def create_department(current_user):
    """
    Create new department.
    Expects: name, code, description, head_name
    Returns: Created department details
    """
    data = request.get_json()
    result = AdminService.create_department(data)
    return jsonify(result), 201 if result.get('success') else 400


@admin_bp.route('/departments/<int:dept_id>', methods=['PUT'])
@token_required
@admin_required
def update_department(current_user, dept_id):
    """
    Update department information.
    Returns: Updated department information
    """
    data = request.get_json()
    result = AdminService.update_department(dept_id, data)
    return jsonify(result), 200 if result.get('success') else 400


@admin_bp.route('/departments/<int:dept_id>', methods=['DELETE'])
@token_required
@admin_required
def delete_department(current_user, dept_id):
    """
    Delete department.
    Returns: Success message
    """
    result = AdminService.delete_department(dept_id)
    return jsonify(result), 200 if result.get('success') else 400


# ==================== SUBJECT MANAGEMENT ====================

@admin_bp.route('/subjects', methods=['GET'])
@token_required
@admin_required
def get_all_subjects(current_user):
    """
    Get all subjects with optional filtering by department.
    Query params: department_id
    Returns: List of subjects
    """
    department_id = request.args.get('department_id', None, type=int)
    result = AdminService.get_all_subjects(department_id)
    return jsonify(result), 200


@admin_bp.route('/subjects/<int:subject_id>', methods=['GET'])
@token_required
@admin_required
def get_subject(current_user, subject_id):
    """
    Get specific subject details.
    Returns: Subject information
    """
    result = AdminService.get_subject_by_id(subject_id)
    return jsonify(result), 200 if result.get('success') else 404


@admin_bp.route('/subjects', methods=['POST'])
@token_required
@admin_required
def create_subject(current_user):
    """
    Create new subject.
    Expects: name, code, credits, department_id, description
    Returns: Created subject details
    """
    data = request.get_json()
    result = AdminService.create_subject(data)
    return jsonify(result), 201 if result.get('success') else 400


@admin_bp.route('/subjects/<int:subject_id>', methods=['PUT'])
@token_required
@admin_required
def update_subject(current_user, subject_id):
    """
    Update subject information.
    Returns: Updated subject information
    """
    data = request.get_json()
    result = AdminService.update_subject(subject_id, data)
    return jsonify(result), 200 if result.get('success') else 400


@admin_bp.route('/subjects/<int:subject_id>', methods=['DELETE'])
@token_required
@admin_required
def delete_subject(current_user, subject_id):
    """
    Delete subject.
    Returns: Success message
    """
    result = AdminService.delete_subject(subject_id)
    return jsonify(result), 200 if result.get('success') else 400


# ==================== MARKS MANAGEMENT ====================

@admin_bp.route('/marks', methods=['GET'])
@token_required
@admin_required
def get_all_marks(current_user):
    """
    Get all marks records with optional filtering.
    Query params: student_id, subject_id, semester
    Returns: List of marks records
    """
    student_id = request.args.get('student_id', None, type=int)
    subject_id = request.args.get('subject_id', None, type=int)
    semester = request.args.get('semester', None, type=int)
    
    result = AdminService.get_all_marks(student_id, subject_id, semester)
    return jsonify(result), 200


@admin_bp.route('/marks/<int:mark_id>', methods=['GET'])
@token_required
@admin_required
def get_mark(current_user, mark_id):
    """
    Get specific marks record.
    Returns: Mark information
    """
    result = AdminService.get_mark_by_id(mark_id)
    return jsonify(result), 200 if result.get('success') else 404


@admin_bp.route('/marks', methods=['POST'])
@token_required
@admin_required
def create_mark(current_user):
    """
    Create new marks record.
    Expects: student_id, subject_id, semester, marks_obtained, total_marks, grade
    Returns: Created marks record
    """
    data = request.get_json()
    result = AdminService.create_mark(data)
    return jsonify(result), 201 if result.get('success') else 400


@admin_bp.route('/marks/<int:mark_id>', methods=['PUT'])
@token_required
@admin_required
def update_mark(current_user, mark_id):
    """
    Update marks record.
    Returns: Updated marks information
    """
    data = request.get_json()
    result = AdminService.update_mark(mark_id, data)
    return jsonify(result), 200 if result.get('success') else 400


@admin_bp.route('/marks/<int:mark_id>', methods=['DELETE'])
@token_required
@admin_required
def delete_mark(current_user, mark_id):
    """
    Delete marks record.
    Returns: Success message
    """
    result = AdminService.delete_mark(mark_id)
    return jsonify(result), 200 if result.get('success') else 400


# ==================== ATTENDANCE MANAGEMENT ====================

@admin_bp.route('/attendance', methods=['GET'])
@token_required
@admin_required
def get_all_attendance(current_user):
    """
    Get all attendance records with optional filtering.
    Query params: student_id, subject_id, date
    Returns: List of attendance records
    """
    student_id = request.args.get('student_id', None, type=int)
    subject_id = request.args.get('subject_id', None, type=int)
    date = request.args.get('date', None)
    
    result = AdminService.get_all_attendance(student_id, subject_id, date)
    return jsonify(result), 200


@admin_bp.route('/attendance/<int:attendance_id>', methods=['GET'])
@token_required
@admin_required
def get_attendance(current_user, attendance_id):
    """
    Get specific attendance record.
    Returns: Attendance information
    """
    result = AdminService.get_attendance_by_id(attendance_id)
    return jsonify(result), 200 if result.get('success') else 404


@admin_bp.route('/attendance', methods=['POST'])
@token_required
@admin_required
def create_attendance(current_user):
    """
    Create new attendance record.
    Expects: student_id, subject_id, attendance_date, is_present, remarks
    Returns: Created attendance record
    """
    data = request.get_json()
    result = AdminService.create_attendance(data)
    return jsonify(result), 201 if result.get('success') else 400


@admin_bp.route('/attendance/<int:attendance_id>', methods=['PUT'])
@token_required
@admin_required
def update_attendance(current_user, attendance_id):
    """
    Update attendance record.
    Returns: Updated attendance information
    """
    data = request.get_json()
    result = AdminService.update_attendance(attendance_id, data)
    return jsonify(result), 200 if result.get('success') else 400


@admin_bp.route('/attendance/<int:attendance_id>', methods=['DELETE'])
@token_required
@admin_required
def delete_attendance(current_user, attendance_id):
    """
    Delete attendance record.
    Returns: Success message
    """
    result = AdminService.delete_attendance(attendance_id)
    return jsonify(result), 200 if result.get('success') else 400


# ==================== DASHBOARD ====================

@admin_bp.route('/dashboard/stats', methods=['GET'])
@token_required
@admin_required
def get_dashboard_stats(current_user):
    """
    Get admin dashboard statistics.
    Returns: Total students, departments, subjects, etc.
    """
    result = AdminService.get_dashboard_stats()
    return jsonify(result), 200
