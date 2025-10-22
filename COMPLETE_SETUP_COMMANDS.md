# Complete Step-by-Step Commands

## Current Status
✓ Virtual environment created (`venv` folder exists)
✓ `requirements.txt` file exists

## Step 1: Activate Virtual Environment
```bash
# In your terminal (you're in: D:\TaxiDriverStop\multi-agent-taxi\)
.\venv\Scripts\activate

# You should see (venv) in your terminal prompt
```

## Step 2: Install All Dependencies
```bash
pip install -r requirements.txt
```

## Step 3: Create Django Project (if not exists)
```bash
# Create main project
django-admin startproject taxi_system .

# Create all app modules
python manage.py startapp passenger_agent
python manage.py startapp driver_agent
python manage.py startapp billing_agent
python manage.py startapp coordinator_agent
python manage.py startapp api_gateway
```

## Step 4: Update Configuration Files

### 4.1: Update `taxi_system/settings.py`
Add these apps to `INSTALLED_APPS`:
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'corsheaders',
    'passenger_agent',
    'driver_agent',
    'billing_agent',
    'coordinator_agent',
    'api_gateway',
]
```

Add CORS middleware:
```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',  # Add this
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

CORS_ALLOW_ALL_ORIGINS = True
```

## Step 5: Copy Model Files

Copy the content from artifacts I provided into these files:

1. **passenger_agent/models.py** - Copy from "passenger_agent/models.py" artifact
2. **driver_agent/models.py** - Copy from "driver_agent/models.py" artifact
3. **billing_agent/models.py** - Copy from "billing_agent/models.py" artifact

## Step 6: Copy Agent Logic Files

Create these new files and copy content:

1. **passenger_agent/agent.py** - Copy from "passenger_agent/agent.py" artifact
2. **driver_agent/agent.py** - Copy from "driver_agent/agent.py" artifact
3. **billing_agent/agent.py** - Copy from "billing_agent/agent.py" artifact
4. **coordinator_agent/agent.py** - Copy from "coordinator_agent/agent.py" artifact

## Step 7: Copy API Gateway Files

1. **api_gateway/views.py** - Copy from "api_gateway/views.py" artifact
2. **api_gateway/urls.py** - Copy from "api_gateway/urls.py" artifact
3. **taxi_system/urls.py** - Replace with "taxi_system/urls.py" artifact

## Step 8: Copy Admin Registration

Update admin files for each app with content from "Register Models in Admin" artifact:
- passenger_agent/admin.py
- driver_agent/admin.py
- billing_agent/admin.py

## Step 9: Create Database

```bash
# Create migrations for all apps
python manage.py makemigrations passenger_agent
python manage.py makemigrations driver_agent
python manage.py makemigrations billing_agent
python manage.py makemigrations coordinator_agent
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

## Step 10: Create Superuser (Admin Account)

```bash
python manage.py createsuperuser

# Enter details when prompted:
# Username: admin
# Email: admin@example.com
# Password: admin123 (or your choice)
```

## Step 11: Create Sample Data (Optional)

```bash
# First create the management command structure
mkdir api_gateway\management
mkdir api_gateway\management\commands

# Create __init__.py files (empty files)
type nul > api_gateway\management\__init__.py
type nul > api_gateway\management\commands\__init__.py

# Create the command file
# Copy content from "create_sample_data.py" artifact
# Save as: api_gateway\management\commands\create_sample_data.py

# Run the command
python manage.py create_sample_data
```

## Step 12: Copy Test File

Copy content from "api_gateway/tests.py" artifact to:
- **api_gateway/tests.py**

## Step 13: Run Tests

```bash
python manage.py test api_gateway
```

Expected output:
```
✓ Test 1 Passed: Ride request created successfully
✓ Test 2 Passed: Driver availability updated
✓ Test 3 Passed: Driver matched successfully
✓ Test 4 Passed: Driver accepted ride
✓ Test 5 Passed: Ride completed and billing calculated
✓ Test 6 Passed: Payment processed and receipt issued
✓ Test 7 Passed: System status retrieved
✓ Test 8 Passed: Ride cancelled successfully

Ran 8 tests in X.XXXs
OK
```

## Step 14: Start Development Server

```bash
python manage.py runserver
```

Server will start at: **http://localhost:8000**

## Step 15: Access the System

### Admin Panel
```
URL: http://localhost:8000/admin/
Username: admin
Password: (what you set in step 10)
```

### API Endpoints
```
Base URL: http://localhost:8000/api/

Available endpoints:
- GET  /api/system/status/
- POST /api/passenger/request-ride/
- GET  /api/passenger/ride-status/<ride_id>/
- POST /api/driver/update-availability/
- POST /api/driver/accept-ride/
- POST /api/driver/reject-ride/
- POST /api/driver/complete-ride/
- POST /api/billing/calculate/
- POST /api/billing/process-payment/
- GET  /api/billing/receipt/<receipt_number>/
- POST /api/coordinator/match-driver/
- POST /api/coordinator/reassign-ride/
- POST /api/coordinator/cancel-ride/
```

## Step 16: Test API with cURL

```bash
# Test system status
curl http://localhost:8000/api/system/status/

# Test ride request
curl -X POST http://localhost:8000/api/passenger/request-ride/ ^
  -H "Content-Type: application/json" ^
  -d "{\"passenger_id\": 1, \"pickup\": \"Downtown\", \"dropoff\": \"Airport\"}"
```

## Directory Structure (Final)

```
multi-agent-taxi/
├── venv/
├── taxi_system/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── passenger_agent/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── agent.py
│   └── tests.py
├── driver_agent/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── agent.py
│   └── tests.py
├── billing_agent/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── agent.py
│   └── tests.py
├── coordinator_agent/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   └── agent.py
├── api_gateway/
│   ├── migrations/
│   ├── management/
│   │   ├── commands/
│   │   │   ├── __init__.py
│   │   │   └── create_sample_data.py
│   │   └── __init__.py
│   ├── __init__.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── requirements.txt
├── manage.py
└── db.sqlite3 (created after migrations)
```

## Troubleshooting

### If you get "Module not found" error:
```bash
pip install django djangorestframework django-cors-headers celery redis requests
```

### If migrations fail:
```bash
# Delete all migrations
find . -path "*/migrations/*.py" -not -name "__init__.py" -delete
find . -path "*/migrations/*.pyc" -delete

# Delete database
del db.sqlite3

# Recreate everything
python manage.py makemigrations
python manage.py migrate
```

### If port 8000 is busy:
```bash
python manage.py runserver 8080
```

## Next Steps

1. Add OpenAI API key for LLM features
2. Implement real geocoding (Google Maps API)
3. Add WebSocket for real-time updates
4. Deploy to production (Heroku/AWS)
5. Add authentication (JWT tokens)