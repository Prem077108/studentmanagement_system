/**
 * Main App component
 * Handles routing between different pages based on user role
 */

import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { AuthProvider } from './context/AuthContext'
import ProtectedRoute from './components/ProtectedRoute'

// Auth Pages
import LoginPage from './pages/auth/LoginPage'
import RegisterPage from './pages/auth/RegisterPage'

// Admin Pages
import AdminDashboard from './pages/admin/AdminDashboard'
import StudentList from './pages/admin/StudentList'
import StudentForm from './pages/admin/StudentForm'
import StudentDetail from './pages/admin/StudentDetail'
import DepartmentList from './pages/admin/DepartmentList'
import DepartmentForm from './pages/admin/DepartmentForm'
import SubjectList from './pages/admin/SubjectList'
import SubjectForm from './pages/admin/SubjectForm'
import MarksList from './pages/admin/MarksList'
import MarksForm from './pages/admin/MarksForm'
import AttendanceList from './pages/admin/AttendanceList'
import AttendanceForm from './pages/admin/AttendanceForm'

// Student Pages
import StudentDashboard from './pages/student/StudentDashboard'
import StudentProfile from './pages/student/StudentProfile'
import StudentMarks from './pages/student/StudentMarks'
import StudentAttendance from './pages/student/StudentAttendance'
import StudentSubjects from './pages/student/StudentSubjects'

function App() {
    return (
        <Router>
            <AuthProvider>
                <Routes>
                    {/* Public Routes */}
                    <Route path="/login" element={<LoginPage />} />
                    <Route path="/register" element={<RegisterPage />} />

                    {/* Admin Routes */}
                    <Route
                        path="/admin"
                        element={<ProtectedRoute requiredRole="admin" element={<AdminDashboard />} />}
                    />
                    <Route
                        path="/admin/students"
                        element={<ProtectedRoute requiredRole="admin" element={<StudentList />} />}
                    />
                    <Route
                        path="/admin/students/new"
                        element={<ProtectedRoute requiredRole="admin" element={<StudentForm />} />}
                    />
                    <Route
                        path="/admin/students/:id"
                        element={<ProtectedRoute requiredRole="admin" element={<StudentDetail />} />}
                    />
                    <Route
                        path="/admin/students/:id/edit"
                        element={<ProtectedRoute requiredRole="admin" element={<StudentForm />} />}
                    />
                    <Route
                        path="/admin/departments"
                        element={<ProtectedRoute requiredRole="admin" element={<DepartmentList />} />}
                    />
                    <Route
                        path="/admin/departments/new"
                        element={<ProtectedRoute requiredRole="admin" element={<DepartmentForm />} />}
                    />
                    <Route
                        path="/admin/departments/:id/edit"
                        element={<ProtectedRoute requiredRole="admin" element={<DepartmentForm />} />}
                    />
                    <Route
                        path="/admin/subjects"
                        element={<ProtectedRoute requiredRole="admin" element={<SubjectList />} />}
                    />
                    <Route
                        path="/admin/subjects/new"
                        element={<ProtectedRoute requiredRole="admin" element={<SubjectForm />} />}
                    />
                    <Route
                        path="/admin/subjects/:id/edit"
                        element={<ProtectedRoute requiredRole="admin" element={<SubjectForm />} />}
                    />
                    <Route
                        path="/admin/marks"
                        element={<ProtectedRoute requiredRole="admin" element={<MarksList />} />}
                    />
                    <Route
                        path="/admin/marks/new"
                        element={<ProtectedRoute requiredRole="admin" element={<MarksForm />} />}
                    />
                    <Route
                        path="/admin/marks/:id/edit"
                        element={<ProtectedRoute requiredRole="admin" element={<MarksForm />} />}
                    />
                    <Route
                        path="/admin/attendance"
                        element={<ProtectedRoute requiredRole="admin" element={<AttendanceList />} />}
                    />
                    <Route
                        path="/admin/attendance/new"
                        element={<ProtectedRoute requiredRole="admin" element={<AttendanceForm />} />}
                    />
                    <Route
                        path="/admin/attendance/:id/edit"
                        element={<ProtectedRoute requiredRole="admin" element={<AttendanceForm />} />}
                    />

                    {/* Student Routes */}
                    <Route
                        path="/student"
                        element={<ProtectedRoute requiredRole="student" element={<StudentDashboard />} />}
                    />
                    <Route
                        path="/student/profile"
                        element={<ProtectedRoute requiredRole="student" element={<StudentProfile />} />}
                    />
                    <Route
                        path="/student/marks"
                        element={<ProtectedRoute requiredRole="student" element={<StudentMarks />} />}
                    />
                    <Route
                        path="/student/attendance"
                        element={<ProtectedRoute requiredRole="student" element={<StudentAttendance />} />}
                    />
                    <Route
                        path="/student/subjects"
                        element={<ProtectedRoute requiredRole="student" element={<StudentSubjects />} />}
                    />

                    {/* Default Routes */}
                    <Route path="/" element={<Navigate to="/login" replace />} />
                    <Route path="*" element={<Navigate to="/login" replace />} />
                </Routes>
            </AuthProvider>
        </Router>
    )
}

export default App
