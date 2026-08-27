/**
 * Admin Dashboard
 * Shows statistics and quick access to main features
 */

import { useState, useEffect } from 'react'
import { Container, Row, Col, Card, Button, Spinner } from 'react-bootstrap'
import { useNavigate } from 'react-router-dom'
import { Users, Building2, BookOpen, BarChart3, ClipboardList, Plus } from 'lucide-react'
import NavBar from '../../components/NavBar'
import Sidebar from '../../components/Sidebar'
import AdminService from '../../services/adminService'

const AdminDashboard = () => {
    const navigate = useNavigate()
    const [stats, setStats] = useState(null)
    const [loading, setLoading] = useState(true)

    useEffect(() => {
        fetchStats()
    }, [])

    const fetchStats = async () => {
        setLoading(true)
        const result = await AdminService.getDashboardStats()
        if (result.success) {
            setStats(result.data)
        }
        setLoading(false)
    }

    const StatCard = ({ icon: Icon, label, value, color, path }) => (
        <Col md={6} lg={4} className="mb-4">
            <Card className="shadow-sm h-100 border-0">
                <Card.Body className="d-flex align-items-center justify-content-between">
                    <div>
                        <p className="text-muted mb-1">{label}</p>
                        <h3 className="mb-0">{value || 0}</h3>
                    </div>
                    <div className={`p-3 rounded-circle bg-${color}`} style={{ opacity: 0.2 }}>
                        <Icon size={32} className={`text-${color}`} />
                    </div>
                </Card.Body>
                <Card.Footer className="bg-white border-top">
                    <Button
                        variant={`outline-${color}`}
                        size="sm"
                        onClick={() => navigate(path)}
                        className="w-100"
                    >
                        Manage <Plus size={16} className="ms-1" />
                    </Button>
                </Card.Footer>
            </Card>
        </Col>
    )

    return (
        <>
            <NavBar />
            <div className="d-flex">
                <Sidebar />
                <div className="flex-grow-1 bg-light">
                    <Container fluid className="py-4">
                        <div className="mb-4">
                            <h2 className="fw-bold mb-1">Dashboard</h2>
                            <p className="text-muted">Welcome to Student Management System</p>
                        </div>

                        {loading ? (
                            <div className="text-center py-5">
                                <Spinner animation="border" />
                            </div>
                        ) : (
                            <Row>
                                <StatCard
                                    icon={Users}
                                    label="Total Students"
                                    value={stats?.total_students}
                                    color="primary"
                                    path="/admin/students"
                                />
                                <StatCard
                                    icon={Building2}
                                    label="Departments"
                                    value={stats?.total_departments}
                                    color="info"
                                    path="/admin/departments"
                                />
                                <StatCard
                                    icon={BookOpen}
                                    label="Subjects"
                                    value={stats?.total_subjects}
                                    color="success"
                                    path="/admin/subjects"
                                />
                                <StatCard
                                    icon={Users}
                                    label="Active Students"
                                    value={stats?.active_students}
                                    color="warning"
                                    path="/admin/students"
                                />
                                <StatCard
                                    icon={BarChart3}
                                    label="Marks Management"
                                    value="Manage"
                                    color="danger"
                                    path="/admin/marks"
                                />
                                <StatCard
                                    icon={ClipboardList}
                                    label="Attendance"
                                    value="Track"
                                    color="secondary"
                                    path="/admin/attendance"
                                />
                            </Row>
                        )}

                        <Row className="mt-5">
                            <Col lg={6}>
                                <Card className="shadow-sm border-0">
                                    <Card.Header className="bg-white border-bottom">
                                        <h5 className="mb-0">Quick Actions</h5>
                                    </Card.Header>
                                    <Card.Body>
                                        <div className="d-grid gap-2">
                                            <Button variant="outline-primary" onClick={() => navigate('/admin/students/new')}>
                                                <Plus size={16} className="me-2" /> Add New Student
                                            </Button>
                                            <Button variant="outline-info" onClick={() => navigate('/admin/departments')}>
                                                <Plus size={16} className="me-2" /> Add Department
                                            </Button>
                                            <Button variant="outline-success" onClick={() => navigate('/admin/subjects')}>
                                                <Plus size={16} className="me-2" /> Add Subject
                                            </Button>
                                        </div>
                                    </Card.Body>
                                </Card>
                            </Col>

                            <Col lg={6}>
                                <Card className="shadow-sm border-0">
                                    <Card.Header className="bg-white border-bottom">
                                        <h5 className="mb-0">System Info</h5>
                                    </Card.Header>
                                    <Card.Body>
                                        <p><strong>Version:</strong> 1.0.0</p>
                                        <p><strong>Status:</strong> <span className="badge bg-success">Active</span></p>
                                        <p><strong>Last Updated:</strong> {new Date().toLocaleDateString()}</p>
                                    </Card.Body>
                                </Card>
                            </Col>
                        </Row>
                    </Container>
                </div>
            </div>
        </>
    )
}

export default AdminDashboard
