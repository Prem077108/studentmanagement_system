/**
 * Placeholder Page Component
 * Used for pages that need to be implemented
 */

import { Container } from 'react-bootstrap'
import NavBar from './NavBar'
import Sidebar from './Sidebar'

const PlaceholderPage = ({ title = 'Page Under Development' }) => {
    return (
        <>
            <NavBar />
            <div className="d-flex">
                <Sidebar />
                <div className="flex-grow-1 bg-light">
                    <Container className="py-5 text-center">
                        <h2>🚧 {title}</h2>
                        <p className="text-muted">This page is under development</p>
                    </Container>
                </div>
            </div>
        </>
    )
}

export default PlaceholderPage
