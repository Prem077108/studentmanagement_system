"""
Student routes.
Handles student-specific endpoints for viewing their profile, marks, and attendance.
"""

from flask import request, jsonify
from app.routes import student_bp
from app.services.student_service import StudentService
from app.utils.decorators import token_required, student_required


@student_bp.route('/profile', methods=['GET'])
@token_required
@student_required
def get_student_profile(current_user):
    """
    Get current student's profile information.
    Returns: Student profile details
    """
    result = StudentService.get_student_profile(current_user.id)
    return jsonify(result), 200 if result.get('success') else 404


@student_bp.route('/profile', methods=['PUT'])
@token_required
@student_required
def update_student_profile(current_user):
    """
    Update current student's profile.
    Expects: Fields to update (phone, address, etc.)
    Returns: Updated profile information
    """
    data = request.get_json()
    result = StudentService.update_student_profile(current_user.id, data)
    return jsonify(result), 200 if result.get('success') else 400


@student_bp.route('/marks', methods=['GET'])
@token_required
@student_required
def get_student_marks(current_user):
    """
    Get all marks for current student.
    Query params: semester, subject_id
    Returns: List of marks records
    """
    semester = request.args.get('semester', None, type=int)
    subject_id = request.args.get('subject_id', None, type=int)
    
    result = StudentService.get_student_marks(current_user.id, semester, subject_id)
    return jsonify(result), 200


@student_bp.route('/marks/<int:mark_id>', methods=['GET'])
@token_required
@student_required
def get_student_mark_detail(current_user, mark_id):
    """
    Get specific marks record for current student.
    Returns: Marks details
    """
    result = StudentService.get_student_mark_detail(current_user.id, mark_id)
    return jsonify(result), 200 if result.get('success') else 404


@student_bp.route('/attendance', methods=['GET'])
@token_required
@student_required
def get_student_attendance(current_user):
    """
    Get all attendance records for current student.
    Query params: subject_id, date_from, date_to
    Returns: List of attendance records
    """
    subject_id = request.args.get('subject_id', None, type=int)
    date_from = request.args.get('date_from', None)
    date_to = request.args.get('date_to', None)
    
    result = StudentService.get_student_attendance(current_user.id, subject_id, date_from, date_to)
    return jsonify(result), 200


@student_bp.route('/attendance/<int:attendance_id>', methods=['GET'])
@token_required
@student_required
def get_student_attendance_detail(current_user, attendance_id):
    """
    Get specific attendance record for current student.
    Returns: Attendance details
    """
    result = StudentService.get_student_attendance_detail(current_user.id, attendance_id)
    return jsonify(result), 200 if result.get('success') else 404


@student_bp.route('/subjects', methods=['GET'])
@token_required
@student_required
def get_student_subjects(current_user):
    """
    Get all subjects enrolled for current student.
    Returns: List of subjects
    """
    result = StudentService.get_student_subjects(current_user.id)
    return jsonify(result), 200


@student_bp.route('/attendance-summary', methods=['GET'])
@token_required
@student_required
def get_attendance_summary(current_user):
    """
    Get attendance summary for current student.
    Returns: Total classes, present, absent, and percentage per subject
    """
    result = StudentService.get_attendance_summary(current_user.id)
    return jsonify(result), 200


@student_bp.route('/marks-summary', methods=['GET'])
@token_required
@student_required
def get_marks_summary(current_user):
    """
    Get marks summary for current student.
    Returns: GPA, total marks, grades by semester
    """
    result = StudentService.get_marks_summary(current_user.id)
    return jsonify(result), 200
