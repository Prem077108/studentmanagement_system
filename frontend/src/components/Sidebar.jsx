/**
 * Sidebar Component
 * Navigation sidebar for admin and student panels
 */

import { useState } from 'react'
import { useNavigate, useLocation } from 'react-router-dom'
import { Offcanvas, Nav } from 'react-bootstrap'
import {
    LayoutDashboard,
    Users,
    Building2,
    BookOpen,
    ClipboardList,
    BarChart3,
    ChevronRight
} from 'lucide-react'
import { useAuth } from '../context/AuthContext'
import './Sidebar.css'

const Sidebar = () => {
    const navigate = useNavigate()
    const location = useLocation()
    const { hasRole } = useAuth()
    const [show, setShow] = useState(false)

    const adminMenuItems = [
        { icon: LayoutDashboard, label: 'Dashboard', path: '/admin' },
        { icon: Users, label: 'Students', path: '/admin/students' },
        { icon: Building2, label: 'Departments', path: '/admin/departments' },
        { icon: BookOpen, label: 'Subjects', path: '/admin/subjects' },
        { icon: BarChart3, label: 'Marks', path: '/admin/marks' },
        { icon: ClipboardList, label: 'Attendance', path: '/admin/attendance' }
    ]

    const studentMenuItems = [
        { icon: LayoutDashboard, label: 'Dashboard', path: '/student' },
        { icon: Users, label: 'Profile', path: '/student/profile' },
        { icon: BarChart3, label: 'Marks', path: '/student/marks' },
        { icon: ClipboardList, label: 'Attendance', path: '/student/attendance' },
        { icon: BookOpen, label: 'Subjects', path: '/student/subjects' }
    ]

    const menuItems = hasRole('admin') ? adminMenuItems : studentMenuItems

    const isActive = (path) => location.pathname === path

    const MenuItem = ({ icon: Icon, label, path }) => (
        <Nav.Link
            onClick={() => {
                navigate(path)
                setShow(false)
            }}
            className={`sidebar-item ${isActive(path) ? 'active' : ''}`}
        >
            <Icon size={20} className="me-2" />
            <span>{label}</span>
            <ChevronRight size={16} className="ms-auto" />
        </Nav.Link>
    )

    return (
        <>
            <Offcanvas show={show} onHide={() => setShow(false)} placement="start" className="d-lg-none">
                <Offcanvas.Header closeButton>
                    <Offcanvas.Title>Menu</Offcanvas.Title>
                </Offcanvas.Header>
                <Offcanvas.Body>
                    <Nav className="flex-column gap-2">
                        {menuItems.map((item, idx) => (
                            <MenuItem key={idx} {...item} />
                        ))}
                    </Nav>
                </Offcanvas.Body>
            </Offcanvas>

            <div className="sidebar d-none d-lg-block bg-light border-end shadow-sm">
                <div className="sidebar-header p-3 border-bottom">
                    <h5 className="m-0">Navigation</h5>
                </div>
                <Nav className="flex-column p-3 gap-2">
                    {menuItems.map((item, idx) => (
                        <MenuItem key={idx} {...item} />
                    ))}
                </Nav>
            </div>

            <button
                className="btn btn-secondary d-lg-none position-fixed bottom-3 start-3"
                onClick={() => setShow(true)}
                style={{ zIndex: 999 }}
            >
                ☰ Menu
            </button>
        </>
    )
}

export default Sidebar
