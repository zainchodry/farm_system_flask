# Farm System Flask

A comprehensive web application for managing farm operations including livestock, crops, tasks, and worker management. Built with Flask, SQLAlchemy, and Flask-Login.

## Features

- **User Authentication**

  - User registration and login system
  - Role-based access control (Admin/Worker)
  - Secure password hashing

- **Admin Dashboard**

  - Overview of total workers
  - Livestock management statistics
  - Pending tasks monitoring
  - Recent tasks activity feed

- **Worker Dashboard**

  - View assigned tasks
  - Track task status (Pending/In Progress/Completed)
  - Personal task management

- **Livestock Management**

  - Track livestock with unique tag IDs
  - Record breed information
  - Monitor health status
  - Track age in months

- **Crop Management**

  - Plan and track crop planting
  - Record harvest dates
  - Monitor crop growth status
  - Manage crop lifecycle

- **Task Assignment**
  - Create and assign tasks to workers
  - Set task descriptions
  - Track task progress
  - View task details

## Tech Stack

- **Backend**: Flask
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: Flask-Login
- **Frontend**: HTML/CSS/JavaScript

## Project Structure

```
farm_system_flask/
├── config.py                 # Configuration settings
├── run.py                    # Application entry point
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── models.py            # Database models (User, Livestock, Crop, Task)
│   ├── forms.py             # WTForms forms (LoginForm, RegistrationForm)
│   ├── extenshions.py       # Flask extensions (db, login_manager)
│   └── routes/
│       ├── __init__.py
│       ├── auth.py          # Authentication routes (register, login, logout)
│       ├── routes.py        # Main routes (dashboard)
│       └── farms.py         # Farm/livestock management routes
├── templates/               # HTML templates
│   ├── base.html           # Base template with navigation
│   ├── dashboard.html      # Admin dashboard
│   ├── worker_dashboard.html # Worker dashboard
│   ├── login.html          # Login page
│   ├── register.html       # Registration page
│   ├── livestock.html      # Livestock management
│   ├── task_detail.html    # Task details view
│   └── assign_task.html    # Task assignment form
└── instance/               # Instance folder for database
```

## Database Models

### User

- `id`: Primary key
- `username`: Unique username
- `email`: Unique email address
- `password`: Hashed password
- `role`: User role (admin/worker)
- `tasks`: Relationship to assigned tasks

### Livestock

- `id`: Primary key
- `tag_id`: Unique identifier for animal
- `breed`: Livestock breed
- `health_status`: Current health status
- `age_months`: Age in months

### Crop

- `id`: Primary key
- `name`: Crop name
- `planting_date`: Date crop was planted
- `harvest_date`: Expected/actual harvest date
- `status`: Current crop status (Growing/Harvested/etc)

### Task

- `id`: Primary key
- `title`: Task title
- `description`: Detailed task description
- `status`: Task status (Pending/In Progress/Completed)
- `user_id`: Assigned worker ID
- `created_at`: Task creation timestamp
- `worker`: Relationship to User

## Installation

### Prerequisites

- Python 3.7+
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**

   ```bash
   git clone farm_system_flask.git
   cd farm_system_flask
   ```

2. **Create a virtual environment**

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set environment variables** (optional)

   ```bash
   export SECRET_KEY="your-secret-key"  # On Windows: set SECRET_KEY=your-secret-key
   ```

5. **Run the application**

   ```bash
   python run.py
   ```

6. **Access the application**
   Open your browser and navigate to `http://localhost:5000`

## Usage

### First Time Setup

1. Visit the registration page to create your account
2. Choose your role (Admin or Worker)
3. Log in with your credentials

### For Admins

- View comprehensive dashboard with farm statistics
- Monitor all workers and their tasks
- Track livestock and crop status
- Assign tasks to workers
- Create and manage livestock records
- Plan and track crops

### For Workers

- View assigned tasks on personal dashboard
- Update task status
- View task details and descriptions

## Configuration

Edit `config.py` to customize:

- Database URI (default: `sqlite:///farm.db`)
- Secret key for sessions
- SQLAlchemy settings

```python
class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///farm.db'
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'super-secret-key'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
```

## API Routes

### Authentication

- `GET/POST /` - User registration
- `GET/POST /login` - User login
- `GET /logout` - User logout

### Dashboard

- `GET /dashboard` - Main dashboard (admin shows stats, workers show tasks)

### Farm Management

- Routes for livestock and crop management (see `farms.py` for details)

## Database

The application uses SQLite with SQLAlchemy ORM. The database file is created automatically on first run at `instance/farm.db`.

To reset the database:

```bash
rm instance/farm.db
python run.py
```

## Security Considerations

- Passwords are hashed using werkzeug security
- Flask-Login manages user sessions securely
- CSRF protection available through Flask-WTF
- Consider setting a strong SECRET_KEY in production

## Troubleshooting

### Application won't start

- Ensure Python 3.7+ is installed
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check that port 5000 is not in use

### Database errors

- Delete `instance/farm.db` and restart to reset the database
- Ensure the `instance/` folder exists and is writable

### Login issues

- Verify credentials are correct
- Check that user was registered successfully
- Clear browser cookies and try again

## Future Enhancements

- Email notifications for task assignments
- Advanced reporting and analytics
- Mobile application support
- Integration with agricultural weather APIs
- Inventory management system
- Performance metrics and analytics dashboard

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues, questions, or suggestions, please open an issue in the repository.

## Author

Developed as a farm management solution to streamline agricultural operations and improve worker coordination.

---

**Version**: 1.0.0  
**Last Updated**: January 2026
