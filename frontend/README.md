# Student Management System - Frontend

A modern React + Vite frontend for the Student Management System with role-based access control, JWT authentication, and Bootstrap UI.

## Technology Stack

- **Framework**: React 18.2.0
- **Build Tool**: Vite 4.4.9
- **Routing**: React Router v6
- **UI Framework**: Bootstrap 5
- **HTTP Client**: Axios
- **Icons**: Lucide React
- **State Management**: Context API

## Project Structure

```
frontend/
├── src/
│   ├── components/          # Reusable components
│   │   ├── NavBar.jsx       # Top navigation bar
│   │   ├── Sidebar.jsx      # Side navigation menu
│   │   ├── ProtectedRoute.jsx   # Route protection component
│   │   └── PlaceholderPage.jsx  # Template for development
│   │
│   ├── pages/               # Page components
│   │   ├── auth/            # Authentication pages
│   │   │   ├── LoginPage.jsx
│   │   │   └── RegisterPage.jsx
│   │   ├── admin/           # Admin management pages
│   │   │   ├── AdminDashboard.jsx
│   │   │   ├── StudentList.jsx
│   │   │   ├── StudentForm.jsx
│   │   │   ├── StudentDetail.jsx
│   │   │   ├── DepartmentList.jsx
│   │   │   ├── DepartmentForm.jsx
│   │   │   ├── SubjectList.jsx
│   │   │   ├── SubjectForm.jsx
│   │   │   ├── MarksList.jsx
│   │   │   ├── MarksForm.jsx
│   │   │   ├── AttendanceList.jsx
│   │   │   └── AttendanceForm.jsx
│   │   └── student/         # Student portal pages
│   │       ├── StudentDashboard.jsx
│   │       ├── StudentProfile.jsx
│   │       ├── StudentMarks.jsx
│   │       ├── StudentAttendance.jsx
│   │       └── StudentSubjects.jsx
│   │
│   ├── services/            # API service layer
│   │   ├── apiClient.js     # Axios instance with interceptors
│   │   ├── authService.js   # Authentication API calls
│   │   ├── studentService.js  # Student data API calls
│   │   └── adminService.js  # Admin CRUD API calls
│   │
│   ├── context/             # React Context for state
│   │   └── AuthContext.jsx  # Authentication state management
│   │
│   ├── App.jsx              # Main app component with routing
│   └── main.jsx             # Vite entry point
│
├── index.html               # HTML template
├── package.json             # Dependencies and scripts
├── vite.config.js           # Vite configuration
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## Installation & Setup

### Prerequisites
- Node.js 16+ and npm/yarn
- Backend server running on `http://localhost:5000`

### Steps

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm run dev
   ```
   The app will be available at `http://localhost:5173`

4. **Build for production**
   ```bash
   npm run build
   ```

5. **Preview production build**
   ```bash
   npm run preview
   ```

## File Responsibilities

### Components

#### `NavBar.jsx`
- Top navigation bar with logo
- User information display
- Dropdown menu for profile and logout
- Uses Lucide icons for UI elements

#### `Sidebar.jsx`
- Navigation menu for admin and student portals
- Role-based menu items
- Active route highlighting
- Responsive design (collapsible on mobile)
- Menu items adapt based on user role

#### `ProtectedRoute.jsx`
- Wrapper component for protected pages
- Checks JWT authentication
- Validates user role
- Redirects unauthenticated users to login
- Shows loading spinner while verifying auth

#### `PlaceholderPage.jsx`
- Template component for pages under development
- Consistent styling with other pages
- Used as base for pending implementations

### Pages - Authentication (`pages/auth/`)

#### `LoginPage.jsx`
- User login form
- Email and password input
- Error handling and display
- Redirect to dashboard on successful login
- Link to registration page
- Demo credentials display

#### `RegisterPage.jsx`
- User registration form
- Email, password, confirm password fields
- Role selection (Student/Admin)
- Password validation
- Success/error alerts
- Redirect to login after successful registration

### Pages - Admin (`pages/admin/`)

#### `AdminDashboard.jsx`
- Dashboard with statistics cards
- Total students, departments, subjects count
- Active students count
- Quick action buttons
- System information
- Responsive grid layout

#### `StudentList.jsx`
- Display all students in table format
- Search functionality by name/roll number
- Pagination support
- CRUD action buttons (View, Edit, Delete)
- Loading states and error handling
- Responsive table design

#### `StudentForm.jsx`
- Create or edit student accounts
- Form fields: email, password, roll number, name, phone, address, DOB, department
- Department dropdown selection
- Form validation
- Success/error notifications
- Cancel button to return to list

#### `StudentDetail.jsx`
- Detailed view of single student
- Tabbed interface (Info, Marks, Attendance)
- Student profile picture placeholder
- Personal information display
- Marks table with grade and status
- Attendance records
- Edit button to modify student

### Pages - Student Portal (`pages/student/`)

- **StudentDashboard.jsx**: Student overview with key metrics
- **StudentProfile.jsx**: View and edit own profile
- **StudentMarks.jsx**: View all marks and GPA
- **StudentAttendance.jsx**: View attendance records with percentage
- **StudentSubjects.jsx**: View enrolled subjects

### Services

#### `apiClient.js`
- Axios instance creation
- Base URL configuration
- Request interceptor to add JWT token
- Response interceptor for error handling
- Auto-redirect on 401 (token expired)

#### `authService.js`
- `login()` - Authenticate user
- `register()` - Create new account
- `getCurrentUser()` - Fetch current user info
- `logout()` - Clear session

#### `studentService.js`
- `getProfile()` - Get student's profile
- `updateProfile()` - Update profile info
- `getMarks()` - Get all marks
- `getMarksSummary()` - Get GPA and semester summary
- `getAttendance()` - Get attendance records
- `getAttendanceSummary()` - Get attendance percentage
- `getSubjects()` - Get enrolled subjects

#### `adminService.js`
- Student CRUD: `getAllStudents()`, `getStudent()`, `createStudent()`, `updateStudent()`, `deleteStudent()`
- Department CRUD: Similar methods for departments
- Subject CRUD: Similar methods for subjects
- Marks CRUD: Similar methods for marks
- Attendance CRUD: Similar methods for attendance
- `getDashboardStats()` - Fetch dashboard statistics

### Context

#### `AuthContext.jsx`
- Manages authentication state (user, token)
- `login()` - Store user and token
- `logout()` - Clear auth state
- `isAuthenticated()` - Check if user is logged in
- `hasRole()` - Check user role
- Stores data in localStorage
- Provides `useAuth` hook for easy access

## Features

### Authentication
- ✅ Login and register with email/password
- ✅ JWT token-based authentication
- ✅ Automatic token refresh on 401
- ✅ Role-based access control (Admin/Student)
- ✅ Protected routes

### Admin Features
- ✅ Dashboard with statistics
- ✅ Manage students (CRUD)
- ✅ Manage departments
- ✅ Manage subjects
- ✅ Manage marks/grades
- ✅ Manage attendance
- ✅ Search and filter capabilities

### Student Features
- ✅ View own profile
- ✅ View marks and GPA
- ✅ View attendance records
- ✅ View enrolled subjects
- ✅ Update profile information

### UI/UX
- ✅ Responsive Bootstrap design
- ✅ Mobile-friendly navigation
- ✅ Loading spinners
- ✅ Error alerts
- ✅ Success notifications
- ✅ Icon-based navigation

## API Integration

The frontend connects to the backend API at `http://localhost:5000/api`.

### Authentication Header
All authenticated requests include:
```
Authorization: Bearer <JWT_TOKEN>
```

### Error Handling
- Invalid/expired tokens redirect to login
- API errors display as alerts
- Network errors are caught and displayed

## Development Tips

### Running Both Frontend and Backend

**Terminal 1 - Backend**
```bash
cd backend
python run.py
```

**Terminal 2 - Frontend**
```bash
cd frontend
npm run dev
```

### Hot Module Replacement (HMR)
Vite provides fast HMR for React. Changes are reflected immediately in the browser.

### Debugging
- Use React Developer Tools browser extension
- Check browser console for errors
- Network tab for API calls

## Building for Production

```bash
npm run build
```

This creates an optimized build in the `dist/` folder ready for deployment.

## Deployment

The frontend can be deployed to:
- Vercel
- Netlify
- GitHub Pages
- Any static hosting service

Just run `npm run build` and upload the `dist/` folder contents.

## Environment Variables

Create a `.env.local` file in the frontend directory:

```
VITE_API_URL=http://localhost:5000/api
```

For Vercel, add `VITE_API_URL` in the project settings and set it to the
public URL of the deployed backend, including `/api` (for example,
`https://your-backend.example.com/api`). Redeploy after changing it.

## Future Enhancements

- [ ] Implement remaining list/form pages
- [ ] Add pagination to all list pages
- [ ] Add export to CSV/PDF
- [ ] Implement real-time notifications
- [ ] Add charts/graphs for statistics
- [ ] Implement file uploads (profile pictures)
- [ ] Add email notifications
- [ ] Implement dark mode
- [ ] Add multi-language support

## Troubleshooting

### Port 5173 Already in Use
```bash
npm run dev -- --port 5174
```

### CORS Errors
Ensure backend is running and CORS is enabled in Flask

### Blank Page
- Check browser console for errors
- Ensure backend API is accessible
- Clear browser cache and restart dev server

## License

MIT

---

For backend documentation, see [Backend README](../backend/README.md)
