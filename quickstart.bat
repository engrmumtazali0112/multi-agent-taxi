@echo off
echo ========================================
echo Multi-Agent Taxi System - Quick Start
echo ========================================
echo.

REM Check if venv exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate venv
echo Activating virtual environment...
call .\venv\Scripts\activate

REM Install dependencies
echo Installing dependencies...
pip install -q -r requirements.txt

REM Check if Django project exists
if not exist "manage.py" (
    echo Creating Django project...
    django-admin startproject taxi_system .
    
    echo Creating Django apps...
    python manage.py startapp passenger_agent
    python manage.py startapp driver_agent
    python manage.py startapp billing_agent
    python manage.py startapp coordinator_agent
    python manage.py startapp api_gateway
    
    echo.
    echo ========================================
    echo IMPORTANT: Manual Steps Required
    echo ========================================
    echo.
    echo 1. Copy all model files from artifacts to respective apps
    echo 2. Copy all agent.py files from artifacts
    echo 3. Copy api_gateway views.py and urls.py
    echo 4. Update taxi_system/settings.py with INSTALLED_APPS
    echo 5. Update taxi_system/urls.py
    echo.
    echo After copying files, run this script again!
    echo ========================================
    pause
    exit /b
)

REM Run migrations
echo Running database migrations...
python manage.py makemigrations 2>nul
python manage.py migrate

REM Check if superuser exists
echo.
echo Checking for superuser...
python manage.py shell -c "from django.contrib.auth.models import User; exit(0 if User.objects.filter(is_superuser=True).exists() else 1)" 2>nul

if errorlevel 1 (
    echo.
    echo ========================================
    echo Create Admin Account
    echo ========================================
    echo.
    python manage.py createsuperuser
)

REM Create sample data
echo.
echo Creating sample data...
python manage.py create_sample_data 2>nul

if errorlevel 1 (
    echo Sample data command not found. Skipping...
)

REM Run tests
echo.
echo Running tests...
python manage.py test api_gateway --verbosity=2

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Starting development server...
echo.
echo Access points:
echo   API: http://localhost:8000/api/
echo   Admin: http://localhost:8000/admin/
echo   System Status: http://localhost:8000/api/system/status/
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

REM Start server
python manage.py runserver