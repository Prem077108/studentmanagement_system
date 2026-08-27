/**
 * Navbar Component
 * Top navigation bar with user menu and logout functionality
 */

import { useNavigate } from 'react-router-dom'
import { Navbar, Nav, Container, Dropdown } from 'react-bootstrap'
import { LogOut, Settings } from 'lucide-react'
import { useAuth } from '../context/AuthContext'

const NavBar = () => {
    const navigate = useNavigate()
    const { user, logout, hasRole } = useAuth()

    const handleLogout = () => {
        logout()
        navigate('/login')
    }

    const handleProfileClick = () => {
        if (hasRole('student')) {
            navigate('/student/profile')
        }
    }

    return (
        <Navbar bg="dark" expand="lg" sticky="top" className="shadow-sm">
            <Container fluid>
                <Navbar.Brand href="/" className="fw-bold text-white">
                    📚 Student Management System
                </Navbar.Brand>
                <Navbar.Toggle aria-controls="basic-navbar-nav" />
                <Navbar.Collapse id="basic-navbar-nav">
                    <Nav className="ms-auto align-items-center gap-3">
                        <span className="text-white">
                            {user?.email}
                        </span>
                        <Dropdown>
                            <Dropdown.Toggle variant="secondary" id="dropdown-user">
                                {user?.role?.toUpperCase()}
                            </Dropdown.Toggle>

                            <Dropdown.Menu align="end">
                                <Dropdown.Item onClick={handleProfileClick} disabled={!hasRole('student')}>
                                    <Settings size={16} className="me-2" />
                                    Profile
                                </Dropdown.Item>
                                <Dropdown.Divider />
                                <Dropdown.Item onClick={handleLogout} className="text-danger">
                                    <LogOut size={16} className="me-2" />
                                    Logout
                                </Dropdown.Item>
                            </Dropdown.Menu>
                        </Dropdown>
                    </Nav>
                </Navbar.Collapse>
            </Container>
        </Navbar>
    )
}

export default NavBar
