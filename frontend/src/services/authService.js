/**
 * Authentication Service
 * Handles login, register, and logout API calls
 */

import apiClient from './apiClient'

const AuthService = {
    /**
     * Login user with email and password
     */
    login: async (email, password) => {
        try {
            const response = await apiClient.post('/auth/login', {
                email,
                password
            })
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Login failed'
            }
        }
    },

    /**
     * Register new user
     */
    register: async (email, password, role = 'student') => {
        try {
            const response = await apiClient.post('/auth/register', {
                email,
                password,
                role
            })
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Registration failed'
            }
        }
    },

    /**
     * Get current user details
     */
    getCurrentUser: async () => {
        try {
            const response = await apiClient.get('/auth/me')
            return {
                success: true,
                data: response.data.data
            }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Failed to fetch user details'
            }
        }
    },

    /**
     * Logout user
     */
    logout: async () => {
        try {
            await apiClient.post('/auth/logout')
            return { success: true }
        } catch (error) {
            return {
                success: false,
                message: error.response?.data?.message || 'Logout failed'
            }
        }
    }
}

export default AuthService
