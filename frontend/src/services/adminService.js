/**
 * Admin Service
 * Handles admin CRUD operations for all entities
 */

import apiClient from './apiClient'

const AdminService = {
    // ==================== STUDENTS ====================
    getAllStudents: async (page = 1, perPage = 10, search = '', departmentId = null) => {
        try {
            const params = { page, per_page: perPage }
            if (search) params.search = search
            if (departmentId) params.department_id = departmentId

            const response = await apiClient.get('/admin/students', { params })
            return {
                success: true,
                data: response.data.data,
                pagination: response.data.pagination
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch students'
            }
        }
    },

    getStudent: async (studentId) => {
        try {
            const response = await apiClient.get(`/admin/students/${studentId}`)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch student'
            }
        }
    },

    createStudent: async (data) => {
        try {
            const response = await apiClient.post('/admin/students', data)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to create student'
            }
        }
    },

    updateStudent: async (studentId, data) => {
        try {
            const response = await apiClient.put(`/admin/students/${studentId}`, data)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to update student'
            }
        }
    },

    deleteStudent: async (studentId) => {
        try {
            await apiClient.delete(`/admin/students/${studentId}`)
            return { success: true }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to delete student'
            }
        }
    },

    // ==================== DEPARTMENTS ====================
    getAllDepartments: async () => {
        try {
            const response = await apiClient.get('/admin/departments')
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch departments'
            }
        }
    },

    getDepartment: async (deptId) => {
        try {
            const response = await apiClient.get(`/admin/departments/${deptId}`)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch department'
            }
        }
    },

    createDepartment: async (data) => {
        try {
            const response = await apiClient.post('/admin/departments', data)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to create department'
            }
        }
    },

    updateDepartment: async (deptId, data) => {
        try {
            const response = await apiClient.put(`/admin/departments/${deptId}`, data)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to update department'
            }
        }
    },

    deleteDepartment: async (deptId) => {
        try {
            await apiClient.delete(`/admin/departments/${deptId}`)
            return { success: true }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to delete department'
            }
        }
    },

    // ==================== SUBJECTS ====================
    getAllSubjects: async (departmentId = null) => {
        try {
            const params = {}
            if (departmentId) params.department_id = departmentId

            const response = await apiClient.get('/admin/subjects', { params })
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch subjects'
            }
        }
    },

    getSubject: async (subjectId) => {
        try {
            const response = await apiClient.get(`/admin/subjects/${subjectId}`)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch subject'
            }
        }
    },

    createSubject: async (data) => {
        try {
            const response = await apiClient.post('/admin/subjects', data)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to create subject'
            }
        }
    },

    updateSubject: async (subjectId, data) => {
        try {
            const response = await apiClient.put(`/admin/subjects/${subjectId}`, data)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to update subject'
            }
        }
    },

    deleteSubject: async (subjectId) => {
        try {
            await apiClient.delete(`/admin/subjects/${subjectId}`)
            return { success: true }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to delete subject'
            }
        }
    },

    // ==================== MARKS ====================
    getAllMarks: async (studentId = null, subjectId = null, semester = null) => {
        try {
            const params = {}
            if (studentId) params.student_id = studentId
            if (subjectId) params.subject_id = subjectId
            if (semester) params.semester = semester

            const response = await apiClient.get('/admin/marks', { params })
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch marks'
            }
        }
    },

    getMark: async (markId) => {
        try {
            const response = await apiClient.get(`/admin/marks/${markId}`)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch mark'
            }
        }
    },

    createMark: async (data) => {
        try {
            const response = await apiClient.post('/admin/marks', data)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to create mark'
            }
        }
    },

    updateMark: async (markId, data) => {
        try {
            const response = await apiClient.put(`/admin/marks/${markId}`, data)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to update mark'
            }
        }
    },

    deleteMark: async (markId) => {
        try {
            await apiClient.delete(`/admin/marks/${markId}`)
            return { success: true }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to delete mark'
            }
        }
    },

    // ==================== ATTENDANCE ====================
    getAllAttendance: async (studentId = null, subjectId = null, date = null) => {
        try {
            const params = {}
            if (studentId) params.student_id = studentId
            if (subjectId) params.subject_id = subjectId
            if (date) params.date = date

            const response = await apiClient.get('/admin/attendance', { params })
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch attendance'
            }
        }
    },

    getAttendance: async (attendanceId) => {
        try {
            const response = await apiClient.get(`/admin/attendance/${attendanceId}`)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch attendance'
            }
        }
    },

    createAttendance: async (data) => {
        try {
            const response = await apiClient.post('/admin/attendance', data)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to create attendance'
            }
        }
    },

    updateAttendance: async (attendanceId, data) => {
        try {
            const response = await apiClient.put(`/admin/attendance/${attendanceId}`, data)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to update attendance'
            }
        }
    },

    deleteAttendance: async (attendanceId) => {
        try {
            await apiClient.delete(`/admin/attendance/${attendanceId}`)
            return { success: true }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to delete attendance'
            }
        }
    },

    // ==================== DASHBOARD ====================
    getDashboardStats: async () => {
        try {
            const response = await apiClient.get('/admin/dashboard/stats')
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch dashboard stats'
            }
        }
    }
}

export default AdminService
