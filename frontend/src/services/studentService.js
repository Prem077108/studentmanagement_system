/**
 * Student Service
 * Handles student-specific API calls
 */

import apiClient from './apiClient'

const StudentService = {
    /**
     * Get student's own profile
     */
    getProfile: async () => {
        try {
            const response = await apiClient.get('/student/profile')
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch profile'
            }
        }
    },

    /**
     * Update student's profile
     */
    updateProfile: async (data) => {
        try {
            const response = await apiClient.put('/student/profile', data)
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to update profile'
            }
        }
    },

    /**
     * Get all marks for student
     */
    getMarks: async (semester = null, subjectId = null) => {
        try {
            const params = {}
            if (semester) params.semester = semester
            if (subjectId) params.subject_id = subjectId

            const response = await apiClient.get('/student/marks', { params })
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

    /**
     * Get marks summary (GPA, semester-wise)
     */
    getMarksSummary: async () => {
        try {
            const response = await apiClient.get('/student/marks-summary')
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch marks summary'
            }
        }
    },

    /**
     * Get all attendance for student
     */
    getAttendance: async (subjectId = null, dateFrom = null, dateTo = null) => {
        try {
            const params = {}
            if (subjectId) params.subject_id = subjectId
            if (dateFrom) params.date_from = dateFrom
            if (dateTo) params.date_to = dateTo

            const response = await apiClient.get('/student/attendance', { params })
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

    /**
     * Get attendance summary (percentage per subject)
     */
    getAttendanceSummary: async () => {
        try {
            const response = await apiClient.get('/student/attendance-summary')
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch attendance summary'
            }
        }
    },

    /**
     * Get enrolled subjects
     */
    getSubjects: async () => {
        try {
            const response = await apiClient.get('/student/subjects')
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
    }
}

export default StudentService
