/**
 * Student Detail Page (Admin)
 * View complete student information
 */

import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { Container, Row, Col, Card, Button, Spinner, Alert, Tab, Tabs } from 'react-bootstrap'
import { ArrowLeft, Edit2 } from 'lucide-react'
import NavBar from '../../components/NavBar'
import Sidebar from '../../components/Sidebar'
import AdminService from '../../services/adminService'
import StudentService from '../../services/studentService'

const StudentDetail = () => {
    const { id } = useParams()
    const navigate = useNavigate()
    const [student, setStudent] = useState(null)
    const [marks, setMarks] = useState([])
    const [attendance, setAttendance] = useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState('')

    useEffect(() => {
        fetchStudentData()
    }, [id])

    const fetchStudentData = async () => {
        try {
            const studentResult = await AdminService.getStudent(id)
            if (studentResult.success) {
                setStudent(studentResult.data)

                // Fetch related data
                const marksResult = await AdminService.getAllMarks(id)
                if (marksResult.success) setMarks(marksResult.data)

                const attendanceResult = await AdminService.getAllAttendance(id)
                if (attendanceResult.success) setAttendance(attendanceResult.data)
            } else {
                setError(studentResult.message)
            }
        } catch (err) {
            setError('Failed to load student data')
        }
        setLoading(false)
    }

    if (loading) {
        return (
            <>
                <NavBar />
                <div className="d-flex">
                    <Sidebar />
                    <div className="flex-grow-1 text-center py-5">
                        <Spinner animation="border" />
                    </div>
                </div>
            </>
        )
    }

    if (error || !student) {
        return (
            <>
                <NavBar />
                <div className="d-flex">
                    <Sidebar />
                    <div className="flex-grow-1">
                        <Container className="py-4">
                            <Alert variant="danger">{error || 'Student not found'}</Alert>
                            <Button onClick={() => navigate('/admin/students')}>Back to Students</Button>
                        </Container>
                    </div>
                </div>
            </>
        )
    }

    return (
        <>
            <NavBar />
            <div className="d-flex">
                <Sidebar />
                <div className="flex-grow-1 bg-light">
                    <Container fluid className="py-4">
                        <Button
                            variant="secondary"
                            onClick={() => navigate('/admin/students')}
                            className="mb-3"
                        >
                            <ArrowLeft size={16} className="me-2" /> Back
                        </Button>

                        <Row>
                            <Col lg={4} className="mb-4">
                                <Card className="shadow-sm border-0">
                                    <Card.Body className="text-center py-5">
                                        <div className="mb-3">
                                            <div
                                                className="mx-auto mb-3 bg-primary text-white rounded-circle d-flex align-items-center justify-content-center"
                                                style={{ width: '100px', height: '100px', fontSize: '40px' }}
                                            >
                                                👤
                                            </div>
                                        </div>
                                        <h4>{`${student.first_name} ${student.last_name}`}</h4>
                                        <p className="text-muted mb-3">Roll: {student.roll_number}</p>
                                        <Button
                                            variant="primary"
                                            size="sm"
                                            onClick={() => navigate(`/admin/students/${id}/edit`)}
                                        >
                                            <Edit2 size={14} className="me-2" /> Edit
                                        </Button>
                                    </Card.Body>
                                </Card>
                            </Col>

                            <Col lg={8}>
                                <Tabs defaultActiveKey="info" className="mb-3">
                                    <Tab eventKey="info" title="Personal Information">
                                        <Card className="shadow-sm border-0">
                                            <Card.Body>
                                                <Row>
                                                    <Col md={6}>
                                                        <p><strong>Email:</strong> {student.user?.email}</p>
                                                        <p><strong>Phone:</strong> {student.phone || '-'}</p>
                                                        <p><strong>DOB:</strong> {student.date_of_birth || '-'}</p>
                                                    </Col>
                                                    <Col md={6}>
                                                        <p><strong>Department:</strong> {student.department?.name || '-'}</p>
                                                        <p><strong>Status:</strong> {student.is_active ? '✓ Active' : '✗ Inactive'}</p>
                                                        <p><strong>Enrolled:</strong> {new Date(student.enrollment_date).toLocaleDateString()}</p>
                                                    </Col>
                                                </Row>
                                                <p><strong>Address:</strong> {student.address || '-'}</p>
                                            </Card.Body>
                                        </Card>
                                    </Tab>

                                    <Tab eventKey="marks" title={`Marks (${marks.length})`}>
                                        <Card className="shadow-sm border-0">
                                            <Card.Body>
                                                {marks.length > 0 ? (
                                                    <div className="table-responsive">
                                                        <table className="table table-sm">
                                                            <thead>
                                                                <tr>
                                                                    <th>Subject</th>
                                                                    <th>Semester</th>
                                                                    <th>Marks</th>
                                                                    <th>Grade</th>
                                                                    <th>Status</th>
                                                                </tr>
                                                            </thead>
                                                            <tbody>
                                                                {marks.map(mark => (
                                                                    <tr key={mark.id}>
                                                                        <td>{mark.subject_name}</td>
                                                                        <td>{mark.semester}</td>
                                                                        <td>{mark.marks_obtained}/{mark.total_marks}</td>
                                                                        <td>{mark.grade}</td>
                                                                        <td>
                                                                            <span className={`badge bg-${mark.is_passed ? 'success' : 'danger'}`}>
                                                                                {mark.is_passed ? 'Passed' : 'Failed'}
                                                                            </span>
                                                                        </td>
                                                                    </tr>
                                                                ))}
                                                            </tbody>
                                                        </table>
                                                    </div>
                                                ) : (
                                                    <p className="text-muted text-center">No marks recorded</p>
                                                )}
                                            </Card.Body>
                                        </Card>
                                    </Tab>

                                    <Tab eventKey="attendance" title={`Attendance (${attendance.length})`}>
                                        <Card className="shadow-sm border-0">
                                            <Card.Body>
                                                {attendance.length > 0 ? (
                                                    <p className="text-muted text-center">Total records: {attendance.length}</p>
                                                ) : (
                                                    <p className="text-muted text-center">No attendance records</p>
                                                )}
                                            </Card.Body>
                                        </Card>
                                    </Tab>
                                </Tabs>
                            </Col>
                        </Row>
                    </Container>
                </div>
            </div>
        </>
    )
}

export default StudentDetail
