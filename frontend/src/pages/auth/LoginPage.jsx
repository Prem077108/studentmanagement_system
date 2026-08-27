/**
 * Login Page
 * Handles user authentication
 */

import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { Container, Row, Col, Form, Button, Alert, Card } from 'react-bootstrap'
import { useAuth } from '../../context/AuthContext'
import AuthService from '../../services/authService'

const LoginPage = () => {
    const navigate = useNavigate()
    const { login } = useAuth()
    const [email, setEmail] = useState('')
    const [password, setPassword] = useState('')
    const [error, setError] = useState('')
    const [loading, setLoading] = useState(false)

    const handleSubmit = async (e) => {
        e.preventDefault()
        setError('')
        setLoading(true)

        const result = await AuthService.login(email, password)

        if (result.success) {
            login(result.data.user, result.data.token)

            // Redirect based on role
            if (result.data.user.role === 'admin') {
                navigate('/admin')
            } else {
                navigate('/student')
            }
        } else {
            setError(result.message)
        }

        setLoading(false)
    }

    return (
        <Container className="d-flex align-items-center justify-content-center" style={{ minHeight: '100vh' }}>
            <Row className="w-100">
                <Col md={6} lg={4} className="mx-auto">
                    <Card className="shadow-lg">
                        <Card.Body className="p-5">
                            <div className="text-center mb-4">
                                <h1 className="mb-2">📚 SMS</h1>
                                <h3 className="mb-3">Student Management</h3>
                                <p className="text-muted">Sign in to your account</p>
                            </div>

                            {error && <Alert variant="danger">{error}</Alert>}

                            <Form onSubmit={handleSubmit}>
                                <Form.Group className="mb-3">
                                    <Form.Label>Email Address</Form.Label>
                                    <Form.Control
                                        type="email"
                                        placeholder="Enter email"
                                        value={email}
                                        onChange={(e) => setEmail(e.target.value)}
                                        required
                                        disabled={loading}
                                    />
                                </Form.Group>

                                <Form.Group className="mb-3">
                                    <Form.Label>Password</Form.Label>
                                    <Form.Control
                                        type="password"
                                        placeholder="Enter password"
                                        value={password}
                                        onChange={(e) => setPassword(e.target.value)}
                                        required
                                        disabled={loading}
                                    />
                                </Form.Group>

                                <Button
                                    variant="primary"
                                    className="w-100 py-2"
                                    type="submit"
                                    disabled={loading}
                                >
                                    {loading ? 'Signing in...' : 'Sign In'}
                                </Button>
                            </Form>

                            <div className="text-center mt-4">
                                <p>
                                    Don't have an account?{' '}
                                    <Link to="/register" className="text-primary fw-bold">
                                        Sign up here
                                    </Link>
                                </p>
                            </div>

                            <div className="mt-4 pt-3 border-top">
                                <p className="text-muted small text-center mb-2">Demo Credentials:</p>
                                <p className="small mb-1"><strong>Admin:</strong> admin@test.com / password</p>
                                <p className="small"><strong>Student:</strong> student@test.com / password</p>
                            </div>
                        </Card.Body>
                    </Card>
                </Col>
            </Row>
        </Container>
    )
}

export default LoginPage
