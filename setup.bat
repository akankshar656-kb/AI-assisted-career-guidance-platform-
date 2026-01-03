@echo off
echo ========================================
echo SkillSync Setup Script
echo ========================================
echo.

echo Step 1: Installing Python dependencies...
pip install -r requirements.txt
echo.

echo Step 2: Database setup instructions
echo Please create MySQL database manually:
echo 1. Open MySQL command line or workbench
echo 2. Run: CREATE DATABASE skillsync_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
echo 3. Update database credentials in skillsync/settings.py if needed
echo.
pause

echo Step 3: Running database migrations...
python manage.py migrate
echo.

echo Step 4: Creating superuser...
echo Please create an admin user:
python manage.py createsuperuser
echo.

echo Step 5: Populating sample data...
python populate_data.py
echo.

echo Step 6: Starting development server...
echo The server will start at http://127.0.0.1:8000
echo.
echo Default login credentials:
echo Admin: username=admin, password=admin123
echo Student: username=student, password=student123
echo.
python manage.py runserver

pause