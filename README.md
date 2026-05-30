# Hostel Management System

A comprehensive web-based hostel management system built with Flask and MySQL, designed to efficiently manage student accommodations, room allocations, fees, and maintenance requests.

## Features

### 👨‍🎓 Student Management
- Register and manage student information
- Track personal and contact details
- Parent/Guardian information
- Admission dates and status

### 🛏️ Room Management
- Manage hostel rooms and facilities
- Track room capacity and occupancy
- Room types: Single, Double, Triple, Quad
- Amenities management
- Real-time availability status

### 🏠 Room Allocation
- Allocate students to rooms
- Track allocation dates and checkout dates
- Monitor room occupancy
- Allocation history

### 💰 Billing System
- Generate fees for students
- Track payment status (Pending/Paid/Overdue)
- Multiple payment methods support
- Fee breakdown by type

### 🔧 Maintenance Management
- Report and track maintenance requests
- Priority-based assignment (Low/Medium/High/Urgent)
- Status tracking (Open/In Progress/Completed/Closed)
- Staff assignment for repairs

### 🏳️ Leave Management
- Student leave request submission
- Approval workflow
- Leave history tracking
- Duration management

### 📝 Visitor Logs
- Track student check-in/check-out
- Visitor information recording
- Purpose tracking

### 📢 Notices & Announcements
- Post hostel notices
- Important announcements
- Date-based tracking

## Tech Stack

- **Backend**: Python Flask
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Authentication**: Flask Sessions with password hashing

## Installation

### Prerequisites
- Python 3.7+
- MySQL 5.7+
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/hostel-management-system.git
   cd hostel-management-system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup MySQL Database**
   ```bash
   mysql -u root -p
   ```
   ```sql
   CREATE DATABASE hostel_db;
   USE hostel_db;
   ```

5. **Import database schema**
   ```bash
   mysql -u root -p hostel_db < database/schema.sql
   ```

6. **Create default admin user**
   ```python
   python
   >>> from werkzeug.security import generate_password_hash
   >>> hash = generate_password_hash('admin123')
   >>> print(hash)
   ```
   Then run in MySQL:
   ```sql
   INSERT INTO users (username, password, email, role) VALUES ('admin', 'YOUR_HASH_HERE', 'admin@hostel.com', 'admin');
   ```

7. **Configure database connection**
   Edit `app.py` and update:
   ```python
   app.config['MYSQL_HOST'] = 'localhost'
   app.config['MYSQL_USER'] = 'root'
   app.config['MYSQL_PASSWORD'] = ''
   app.config['MYSQL_DB'] = 'hostel_db'
   ```

8. **Run the application**
   ```bash
   python app.py
   ```

9. **Access the application**
   Open your browser and go to `http://localhost:5000`

## Default Login Credentials

- **Username**: admin
- **Password**: admin123

> ⚠️ Change these credentials in production!

## Database Schema

### Tables

1. **users** - System users (Admin, Staff, Warden)
2. **students** - Student information
3. **rooms** - Hostel rooms
4. **allocations** - Room allocations to students
5. **fees** - Fee tracking and billing
6. **maintenance_requests** - Complaint/maintenance tracking
7. **visit_logs** - Check-in/check-out and visitor logs
8. **notices** - Hostel notices and announcements
9. **leave_requests** - Student leave requests

## User Roles

- **Admin**: Full system access, manage users, students, rooms
- **Warden**: Manage allocations, fees, maintenance
- **Staff**: View and respond to maintenance requests

## API Endpoints

### Authentication
- `POST /login` - User login
- `GET /logout` - User logout

### Students
- `GET /students` - List all students
- `POST /students/add` - Add new student

### Rooms
- `GET /rooms` - List all rooms
- `POST /rooms/add` - Add new room

### Allocations
- `GET /allocations` - List allocations
- `POST /allocations/add` - Create allocation

### Fees
- `GET /fees` - List fees

### Maintenance
- `GET /maintenance` - List maintenance requests
- `POST /maintenance/add` - Create maintenance request

### Leave
- `GET /leave` - List leave requests

## Project Structure

```
hostel-management-system/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── database/
│   └── schema.sql       # Database schema
├── templates/
│   ├── base.html        # Base template
│   ├── login.html       # Login page
│   ├── dashboard.html   # Dashboard
│   ├── students.html    # Students list
│   ├── add_student.html # Add student form
│   ├── rooms.html       # Rooms list
│   ├── add_room.html    # Add room form
│   └── ...
├── static/
│   ├── css/
│   ├── js/
│   └── images/
└── README.md
```

## Future Enhancements

- [ ] REST API endpoints
- [ ] Mobile application
- [ ] Email notifications
- [ ] SMS alerts
- [ ] Online payment integration
- [ ] Report generation (PDF)
- [ ] Dashboard analytics
- [ ] Multi-language support
- [ ] Two-factor authentication
- [ ] Advanced search and filtering

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, email support@hostelmanagement.com or open an issue on GitHub.

## Author

Created with ❤️ for better hostel management

---

**Note**: This is a demo version. For production use, ensure:
- Proper security measures (HTTPS, CSRF protection)
- Regular database backups
- User authentication enhancements
- Input validation and sanitization
- Environment-based configuration
