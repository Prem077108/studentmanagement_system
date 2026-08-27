/**
 * Student Form Page (Admin)
 * Create or edit student accounts
 */

import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { Container, Row, Col, Form, Button, Spinner, Alert, Card } from 'react-bootstrap'
import NavBar from '../../components/NavBar'
import Sidebar from '../../components/Sidebar'
import AdminService from '../../services/adminService'

const StudentForm = () => {
    const { id } = useParams()
    const navigate = useNavigate()
    const isEditing = !!id

    const [formData, setFormData] = useState({
        email: '',
        password: '',
        roll_number: '',
        first_name: '',
        last_name: '',
        phone: '',
        address: '',
        department_id: ''
    })
    const [departments, setDepartments] = useState([])
    const [loading, setLoading] = useState(isEditing)
    const [error, setError] = useState('')
    const [success, setSuccess] = useState('')

    useEffect(() => {
        fetchDepartments()
        if (isEditing) {
            fetchStudent()
        }
    }, [])

    const fetchDepartments = async () => {
        const result = await AdminService.getAllDepartments()
        if (result.success) {
            setDepartments(result.data)
        }
    }

    const fetchStudent = async () => {
        const result = await AdminService.getStudent(id)
        if (result.success) {
            setFormData({
                ...result.data,
                email: result.data.user?.email || '',
                password: '' // Don't show password in edit
            })
        } else {
            setError(result.message)
        }
        setLoading(false)
    }

    const handleChange = (e) => {
        const { name, value } = e.target
        setFormData(prev => ({
            ...prev,
            [name]: value
        }))
    }

    const handleSubmit = async (e) => {
        e.preventDefault()
        setError('')
        setSuccess('')

        try {
            let result
            if (isEditing) {
                result = await AdminService.updateStudent(id, formData)
            } else {
                result = await AdminService.createStudent(formData)
            }

            if (result.success) {
                setSuccess(isEditing ? 'Student updated successfully!' : 'Student created successfully!')
                setTimeout(() => {
                    navigate('/admin/students')
                }, 2000)
            } else {
                setError(result.message)
            }
        } catch (err) {
            setError('An error occurred')
        }
    }

    return (
        <>
            <NavBar />
            <div className="d-flex">
                <Sidebar />
                <div className="flex-grow-1 bg-light">
                    <Container className="py-4">
                        <Row>
                            <Col lg={8} className="mx-auto">
                                <div className="mb-4">
                                    <h2 className="fw-bold mb-1">
                                        {isEditing ? 'Edit Student' : 'Add New Student'}
                                    </h2>
                                    <p className="text-muted">
                                        {isEditing ? 'Update student information' : 'Create a new student account'}
                                    </p>
                                </div>

                                {error && <Alert variant="danger">{error}</Alert>}
                                {success && <Alert variant="success">{success}</Alert>}

                                {loading ? (
                                    <div className="text-center py-5">
                                        <Spinner animation="border" />
                                    </div>
                                ) : (
                                    <Card className="shadow-sm border-0">
                                        <Card.Body className="p-4">
                                            <Form onSubmit={handleSubmit}>
                                                <Row>
                                                    <Col md={6}>
                                                        <Form.Group className="mb-3">
                                                            <Form.Label>Email</Form.Label>
                                                            <Form.Control
                                                                type="email"
                                                                name="email"
                                                                value={formData.email}
                                                                onChange={handleChange}
                                                                required
                                                                disabled={isEditing}
                                                            />
                                                        </Form.Group>
                                                    </Col>
                                                    {!isEditing && (
                                                        <Col md={6}>
                                                            <Form.Group className="mb-3">
                                                                <Form.Label>Password</Form.Label>
                                                                <Form.Control
                                                                    type="password"
                                                                    name="password"
                                                                    value={formData.password}
                                                                    onChange={handleChange}
                                                                    required
                                                                />
                                                            </Form.Group>
                                                        </Col>
                                                    )}
                                                </Row>

                                                <Row>
                                                    <Col md={6}>
                                                        <Form.Group className="mb-3">
                                                            <Form.Label>Roll Number</Form.Label>
                                                            <Form.Control
                                                                type="text"
                                                                name="roll_number"
                                                                value={formData.roll_number}
                                                                onChange={handleChange}
                                                                required
                                                            />
                                                        </Form.Group>
                                                    </Col>
                                                    <Col md={6}>
                                                        <Form.Group className="mb-3">
                                                            <Form.Label>Department</Form.Label>
                                                            <Form.Select
                                                                name="department_id"
                                                                value={formData.department_id}
                                                                onChange={handleChange}
                                                            >
                                                                <option value="">Select Department</option>
                                                                {departments.map(dept => (
                                                                    <option key={dept.id} value={dept.id}>
                                                                        {dept.name}
                                                                    </option>
                                                                ))}
                                                            </Form.Select>
                                                        </Form.Group>
                                                    </Col>
                                                </Row>

                                                <Row>
                                                    <Col md={6}>
                                                        <Form.Group className="mb-3">
                                                            <Form.Label>First Name</Form.Label>
                                                            <Form.Control
                                                                type="text"
                                                                name="first_name"
                                                                value={formData.first_name}
                                                                onChange={handleChange}
                                                                required
                                                            />
                                                        </Form.Group>
                                                    </Col>
                                                    <Col md={6}>
                                                        <Form.Group className="mb-3">
                                                            <Form.Label>Last Name</Form.Label>
                                                            <Form.Control
                                                                type="text"
                                                                name="last_name"
                                                                value={formData.last_name}
                                                                onChange={handleChange}
                                                                required
                                                            />
                                                        </Form.Group>
                                                    </Col>
                                                </Row>

                                                <Row>
                                                    <Col md={6}>
                                                        <Form.Group className="mb-3">
                                                            <Form.Label>Phone</Form.Label>
                                                            <Form.Control
                                                                type="tel"
                                                                name="phone"
                                                                value={formData.phone}
                                                                onChange={handleChange}
                                                            />
                                                        </Form.Group>
                                                    </Col>
                                                    <Col md={6}>
                                                        <Form.Group className="mb-3">
                                                            <Form.Label>Date of Birth</Form.Label>
                                                            <Form.Control
                                                                type="date"
                                                                name="date_of_birth"
                                                                value={formData.date_of_birth || ''}
                                                                onChange={handleChange}
                                                            />
                                                        </Form.Group>
                                                    </Col>
                                                </Row>

                                                <Form.Group className="mb-4">
                                                    <Form.Label>Address</Form.Label>
                                                    <Form.Control
                                                        as="textarea"
                                                        rows={3}
                                                        name="address"
                                                        value={formData.address}
                                                        onChange={handleChange}
                                                    />
                                                </Form.Group>

                                                <div className="d-flex gap-2">
                                                    <Button variant="primary" type="submit">
                                                        {isEditing ? 'Update' : 'Create'} Student
                                                    </Button>
                                                    <Button
                                                        variant="secondary"
                                                        onClick={() => navigate('/admin/students')}
                                                    >
                                                        Cancel
                                                    </Button>
                                                </div>
                                            </Form>
                                        </Card.Body>
                                    </Card>
                                )}
                            </Col>
                        </Row>
                    </Container>
                </div>
            </div>
        </>
    )
}

export default StudentForm
