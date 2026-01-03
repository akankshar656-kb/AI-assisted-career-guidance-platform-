# SkillSync - AI-Assisted Career Guidance & Job Readiness Platform

## 🚀 Project Overview

SkillSync is a comprehensive web application built with Django that helps users assess their skills, track learning progress, and match with suitable job roles. The platform features skill management, assessments, job role matching, and progress tracking.

## 🛠️ Tech Stack

- **Backend**: Python 3.8+, Django 4.2.7
- **Database**: MySQL 8.0+
- **Frontend**: HTML5, CSS3, Bootstrap 5.1.3
- **Authentication**: Django built-in authentication
- **Icons**: Font Awesome 6.0
- **Charts**: Chart.js

## 📁 Project Structure

```
skillsync/
├── skillsync/                 # Main project directory
│   ├── __init__.py
│   ├── settings.py           # Django settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── core/                     # Main application
│   ├── models.py            # Database models
│   ├── views.py             # View functions
│   ├── forms.py             # Django forms
│   ├── admin.py             # Admin configuration
│   ├── urls.py              # App URL patterns
│   ├── signals.py           # Django signals
│   └── apps.py              # App configuration
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   ├── core/               # Core app templates
│   └── registration/       # Authentication templates
├── static/                  # Static files
│   ├── css/                # Custom CSS
│   └── js/                 # Custom JavaScript
├── media/                   # User uploaded files
├── requirements.txt         # Python dependencies
├── populate_data.py        # Sample data script
├── database_schema.sql     # Raw SQL schema
└── manage.py               # Django management script
```

## 🗄️ Database Schema

### Core Models:
1. **User** (Django built-in) - User authentication
2. **UserProfile** - Extended user information
3. **Skill** - Available skills in the system
4. **JobRole** - Job positions with requirements
5. **JobRoleSkill** - Many-to-many relationship with required levels
6. **UserSkill** - User's skills with proficiency levels
7. **Assessment** - Skill assessments/tests
8. **Question** - MCQ questions for assessments
9. **TestResult** - User's assessment results
10. **UserProgress** - Learning progress tracking

### Key Relationships:
- User ↔ UserProfile (One-to-One)
- User ↔ UserSkill (One-to-Many)
- Skill ↔ JobRole (Many-to-Many through JobRoleSkill)
- Assessment ↔ Question (One-to-Many)
- User ↔ TestResult (One-to-Many)

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- MySQL 8.0 or higher
- pip (Python package manager)

### Step 1: Clone/Setup Project
```bash
# Navigate to your Django directory
cd c:\akanksha\DJANGO\skillsync

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Database Setup
```bash
# Create MySQL database
mysql -u root -p
CREATE DATABASE skillsync_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
exit
```

### Step 3: Configure Settings
Update `skillsync/settings.py` with your database credentials:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'skillsync_db',
        'USER': 'your_mysql_username',
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### Step 4: Run Migrations
```bash
# Create and apply migrations
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser
```bash
python manage.py createsuperuser
```

### Step 6: Populate Sample Data
```bash
python populate_data.py
```

### Step 7: Run Development Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` to access the application.

## 👥 Default Login Credentials

After running `populate_data.py`:
- **Admin**: username=`admin`, password=`admin123`
- **Student**: username=`student`, password=`student123`

## 🎯 Core Features

### 1. User Authentication
- User registration with profile creation
- Login/logout functionality
- Role-based access (Admin/Student)
- Password validation and security

### 2. Skill Management
- Browse available skills by category
- Add skills to user profile with proficiency levels
- Self-assessment vs verified skills
- Skill categorization (Technical, Soft Skills, etc.)

### 3. Assessment System
- MCQ-based skill assessments
- Timed assessments with auto-submission
- Automatic scoring and result generation
- Skill level verification upon passing

### 4. Job Role Matching
- Compare user skills with job requirements
- Calculate readiness percentage
- Show matched and missing skills
- Prioritize roles by compatibility

### 5. Progress Tracking
- Track learning progress for each skill
- Update status (Not Started, In Progress, Completed)
- Progress percentage tracking
- Visual progress indicators

### 6. Dashboard & Analytics
- User dashboard with key metrics
- Job readiness overview
- Recent test results
- Quick action buttons

### 7. Admin Features
- Manage skills and categories
- Create and manage assessments
- Add questions to assessments
- View user analytics and performance

## 🔧 Key Django Concepts Demonstrated

### Models & Database Design
- Complex model relationships (One-to-One, One-to-Many, Many-to-Many)
- Custom model methods and properties
- Database indexing and optimization
- Django signals for automatic profile creation

### Views & URL Patterns
- Function-based views (FBV)
- Authentication decorators (@login_required)
- Permission checking (user_passes_test)
- Form handling and validation
- Pagination implementation

### Templates & Frontend
- Template inheritance and blocks
- Context processors and template tags
- Bootstrap integration
- Responsive design principles
- Dynamic content rendering

### Forms & Validation
- ModelForms and custom forms
- Form validation and error handling
- Dynamic form generation
- File upload handling

### Admin Interface
- Custom admin classes
- Inline editing
- List filters and search
- Custom admin actions

## 🎨 Frontend Features

### Responsive Design
- Mobile-first approach with Bootstrap
- Responsive navigation and layouts
- Card-based UI components
- Progress bars and visual indicators

### Interactive Elements
- Assessment timer with JavaScript
- Dynamic form updates
- Modal dialogs and confirmations
- Hover effects and transitions

### User Experience
- Intuitive navigation structure
- Clear visual feedback
- Loading states and error handling
- Accessibility considerations

## 📊 Sample Data Included

### Skills (12 total)
- **Technical**: Python, JavaScript, React, Django, SQL, HTML/CSS, Git
- **Soft Skills**: Communication, Leadership, Problem Solving, Teamwork, Time Management

### Job Roles (5 total)
- Full Stack Developer (Mid-level)
- Frontend Developer (Entry-level)
- Backend Developer (Entry-level)
- Python Developer (Entry-level)
- Team Lead (Senior-level)

### Assessments
- Python Fundamentals Assessment (3 sample questions)
- Expandable for other skills

## 🔍 Interview Preparation

### Architecture Questions
**Q: Explain the overall architecture of SkillSync.**
**A**: SkillSync follows Django's MVT (Model-View-Template) pattern with:
- **Models**: Define data structure and relationships
- **Views**: Handle business logic and user requests
- **Templates**: Render HTML with dynamic content
- **URLs**: Route requests to appropriate views

### Database Design Questions
**Q: How did you design the job role matching system?**
**A**: Used a many-to-many relationship between JobRole and Skill through JobRoleSkill model, which stores required proficiency levels. The matching algorithm compares user skills with job requirements and calculates readiness percentage.

### Technical Challenges
**Q: What was the most challenging part of the project?**
**A**: Implementing the dynamic assessment system with:
- Timer functionality using JavaScript
- Dynamic form generation based on questions
- Automatic scoring and skill level updates
- Preventing data loss during assessment

### Scalability Considerations
**Q: How would you scale this application?**
**A**: 
- Database optimization with proper indexing
- Caching frequently accessed data
- API development for mobile apps
- Background task processing for assessments
- CDN for static files

## 🚀 Deployment Options

### Local Development
```bash
python manage.py runserver 0.0.0.0:8000
```

### Production Deployment
1. **Environment Variables**: Use python-decouple for sensitive data
2. **Static Files**: Configure STATIC_ROOT and run collectstatic
3. **Database**: Use production database settings
4. **Web Server**: Deploy with Gunicorn + Nginx
5. **Security**: Enable HTTPS, set DEBUG=False

### Docker Deployment (Optional)
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

## 🐛 Common Issues & Solutions

### Database Connection Error
- Ensure MySQL is running
- Check database credentials in settings.py
- Verify database exists and user has permissions

### Migration Issues
```bash
# Reset migrations if needed
python manage.py migrate --fake-initial
```

### Static Files Not Loading
```bash
# Collect static files
python manage.py collectstatic
```

### Permission Denied Errors
- Check file permissions
- Ensure proper user roles in database

## 📈 Future Enhancements

### Phase 1
- Email notifications for assessment results
- Resume upload and keyword extraction
- Skill recommendations based on job market

### Phase 2
- REST API development
- Mobile app integration
- Advanced analytics dashboard
- Machine learning for skill gap analysis

### Phase 3
- Integration with job portals
- Certification tracking
- Learning resource recommendations
- Peer comparison features

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📄 License

This project is created for educational purposes and portfolio demonstration.

## 📞 Support

For questions or issues:
- Check the troubleshooting section
- Review Django documentation
- Contact the development team

---

**Built with ❤️ using Django & Bootstrap**