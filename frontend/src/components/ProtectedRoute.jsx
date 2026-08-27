/**
 * Protected Route Component
 * Restricts access to routes based on authentication and role
 */

import { Navigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

const ProtectedRoute = ({ element, requiredRole = null }) => {
    const { isAuthenticated, hasRole, loading } = useAuth()

    if (loading) {
        return (
            <div className="d-flex justify-content-center align-items-center" style={{ height: '100vh' }}>
                <div className="spinner-border" role="status">
                    <span className="visually-hidden">Loading...</span>
                </div>
            </div>
        )
    }

    if (!isAuthenticated()) {
        return <Navigate to="/login" replace />
    }

    if (requiredRole && !hasRole(requiredRole)) {
        return <Navigate to="/" replace />
    }

    return element
}

export default ProtectedRoute
