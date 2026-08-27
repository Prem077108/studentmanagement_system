/**
 * Student List Page (Admin)
 * Displays all students with CRUD operations
 */

import { useState, useEffect } from 'react'
import { Container, Row, Col, Table, Button, Form, Spinner, Alert, Pagination } from 'react-bootstrap'
import { useNavigate } from 'react-router-dom'
import { Plus, Edit2, Trash2, Eye } from 'lucide-react'
import NavBar from '../../components/NavBar'
import Sidebar from '../../components/Sidebar'
import AdminService from '../../services/adminService'

const StudentList = () => {
    const navigate = useNavigate()
    const [students, setStudents] = useState([])
    const [pagination, setPagination] = useState({})
    const [search, setSearch] = useState('')
    const [currentPage, setCurrentPage] = useState(1)
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState('')

    useEffect(() => {
        fetchStudents(currentPage)
    }, [search, currentPage])

    const fetchStudents = async (page) => {
        setLoading(true)
        setError('')
        const result = await AdminService.getAllStudents(page, 10, search)
        if (result.success) {
            setStudents(result.data)
            setPagination(result.pagination)
        } else {
            setError(result.message)
        }
        setLoading(false)
    }

    const handleDelete = async (studentId) => {
        if (window.confirm('Are you sure you want to delete this student?')) {
            const result = await AdminService.deleteStudent(studentId)
            if (result.success) {
                fetchStudents(currentPage)
            } else {
                setError(result.message)
            }
        }
    }

    return (
        <>
            <NavBar />
            <div className="d-flex">
                <Sidebar />
                <div className="flex-grow-1 bg-light">
                    <Container fluid className="py-4">
                        <div className="mb-4 d-flex justify-content-between align-items-center">
                            <div>
                                <h2 className="fw-bold mb-1">Students</h2>
                                <p className="text-muted">Manage student accounts and profiles</p>
                            </div>
                            <Button
                                variant="primary"
                                onClick={() => navigate('/admin/students/new')}
                            >
                                <Plus size={16} className="me-2" /> Add Student
                            </Button>
                        </div>

                        {error && <Alert variant="danger">{error}</Alert>}

                        <div className="bg-white rounded shadow-sm p-3 mb-4">
                            <Form.Control
                                placeholder="Search by name or roll number..."
                                value={search}
                                onChange={(e) => {
                                    setSearch(e.target.value)
                                    setCurrentPage(1)
                                }}
                            />
                        </div>

                        {loading ? (
                            <div className="text-center py-5">
                                <Spinner animation="border" />
                            </div>
                        ) : (
                            <>
                                <div className="bg-white rounded shadow-sm overflow-hidden">
                                    <Table hover responsive className="mb-0">
                                        <thead className="bg-light">
                                            <tr>
                                                <th>Roll Number</th>
                                                <th>Name</th>
                                                <th>Email</th>
                                                <th>Phone</th>
                                                <th>Actions</th>
                                            </tr>
                                        </thead>
                                        <tbody>
                                            {students.length > 0 ? (
                                                students.map((student) => (
                                                    <tr key={student.id}>
                                                        <td className="fw-bold">{student.roll_number}</td>
                                                        <td>{`${student.first_name} ${student.last_name}`}</td>
                                                        <td>{student.user?.email}</td>
                                                        <td>{student.phone || '-'}</td>
                                                        <td>
                                                            <div className="d-flex gap-2">
                                                                <Button
                                                                    variant="info"
                                                                    size="sm"
                                                                    onClick={() => navigate(`/admin/students/${student.id}`)}
                                                                    title="View"
                                                                >
                                                                    <Eye size={16} />
                                                                </Button>
                                                                <Button
                                                                    variant="warning"
                                                                    size="sm"
                                                                    onClick={() => navigate(`/admin/students/${student.id}/edit`)}
                                                                    title="Edit"
                                                                >
                                                                    <Edit2 size={16} />
                                                                </Button>
                                                                <Button
                                                                    variant="danger"
                                                                    size="sm"
                                                                    onClick={() => handleDelete(student.id)}
                                                                    title="Delete"
                                                                >
                                                                    <Trash2 size={16} />
                                                                </Button>
                                                            </div>
                                                        </td>
                                                    </tr>
                                                ))
                                            ) : (
                                                <tr>
                                                    <td colSpan="5" className="text-center py-4 text-muted">
                                                        No students found
                                                    </td>
                                                </tr>
                                            )}
                                        </tbody>
                                    </Table>
                                </div>

                                {pagination.pages > 1 && (
                                    <div className="mt-4 d-flex justify-content-center">
                                        <Pagination>
                                            {Array.from({ length: pagination.pages }, (_, i) => i + 1).map((page) => (
                                                <Pagination.Item
                                                    key={page}
                                                    active={page === currentPage}
                                                    onClick={() => setCurrentPage(page)}
                                                >
                                                    {page}
                                                </Pagination.Item>
                                            ))}
                                        </Pagination>
                                    </div>
                                )}
                            </>
                        )}
                    </Container>
                </div>
            </div>
        </>
    )
}

export default StudentList
