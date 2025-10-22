# 🚀 START HERE - Quick Reference Guide

## ✅ What You Have
- ✓ Virtual environment (`venv` folder)
- ✓ `requirements.txt` file
- ✓ VS Code project open

## 📋 Step-by-Step Setup (Copy & Paste)

### 1️⃣ Activate Virtual Environment
```bash
.\venv\Scripts\activate
```
**You should see `(venv)` in your terminal**

---

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

---

### 3️⃣ Create Django Project & Apps
```bash
# Create main project
django-admin startproject taxi_system .

# Create all agent apps
python manage.py startapp passenger_agent
python manage.py startapp driver_agent
python manage.py startapp billing_agent
python manage.py startapp coordinator_agent
python manage.py startapp api_gateway
```

---

### 4️⃣ Update Configuration

**Edit `taxi_system/settings.py`** - Add these to INSTALLED_APPS:
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',          # Add this
    'corsheaders',             # Add this
    'passenger_agent',         # Add this
    'driver_agent',            # Add this
    'billing_agent',           # Add this
    'coordinator_agent',       # Add this
    'api_gateway',             # Add this
]
```

Add CORS middleware in MIDDLEWARE list:
```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',  # Add this line
    'django.middleware.common.CommonMiddleware',
    # ... rest of middleware
]

# Add at the end of settings.py
CORS_ALLOW_ALL_ORIGINS = True
```

---

### 5️⃣ Copy Files from Artifacts

**I've provided all the code in artifacts. Copy them to these locations:**

| Artifact Name | Copy To |
|--------------|---------|
| `passenger_agent/models.py` | `passenger_agent/models.py` |
| `passenger_agent/agent.py` | `passenger_agent/agent.py` (CREATE NEW) |
| `driver_agent/models.py` | `driver_agent/models.py` |
| `driver_agent/agent.py` | `driver_agent/agent.py` (CREATE NEW) |
| `billing_agent/models.py` | `billing_agent/models.py` |
| `billing_agent/agent.py` | `billing_agent/agent.py` (CREATE NEW) |
| `coordinator_agent/agent.py` | `coordinator_agent/agent.py` (CREATE NEW) |
| `api_gateway/views.py` | `api_gateway/views.py` |
| `api_gateway/urls.py` | `api_gateway/urls.py` (CREATE NEW) |
| `taxi_system/urls.py` | `taxi_system/urls.py` (REPLACE) |
| Admin files | `passenger_agent/admin.py`, `driver_agent/admin.py`, `billing_agent/admin.py` |
| `api_gateway/tests.py` | `api_gateway/tests.py` |

---

### 6️⃣ Setup Database
```bash
# Create migrations
python manage.py makemigrations passenger_agent
python manage.py makemigrations driver_agent
python manage.py makemigrations billing_agent
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

---

### 7️⃣ Create Admin User
```bash
python manage.py createsuperuser

# Enter when prompted:
# Username: admin
# Email: admin@example.com
# Password: admin123 (or your choice)
```

---

### 8️⃣ Create Sample Data (Optional)

**First, create the command structure:**
```bash
mkdir api_gateway\management
mkdir api_gateway\management\commands
type nul > api_gateway\management\__init__.py
type nul > api_gateway\management\commands\__init__.py
```

**Then create file:** `api_gateway\management\commands\create_sample_data.py`
(Copy content from the artifact)

**Run the command:**
```bash
python manage.py create_sample_data
```

---

### 9️⃣ Run Tests
```bash
python manage.py test api_gateway
```

**Expected output:**
```
✓ Test 1 Passed: Ride request created successfully
✓ Test 2 Passed: Driver availability updated
✓ Test 3 Passed: Driver matched successfully
...
Ran 8 tests in X.XXXs
OK
```

---

### 🔟 Start the Server
```bash
python manage.py runserver
```

**Server will run at:** http://localhost:8000

---

## 🎯 Quick Test Commands

### Test System Status
```bash
curl http://localhost:8000/api/system/status/
```

### Test Ride Request
```bash
curl -X POST http://localhost:8000/api/passenger/request-ride/ ^
  -H "Content-Type: application/json" ^
  -d "{\"passenger_id\": 1, \"pickup\": \"Downtown\", \"dropoff\": \"Airport\"}"
```

---

## 📍 Access Points

| Service | URL | Credentials |
|---------|-----|-------------|
| **API Base** | http://localhost:8000/api/ | - |
| **Admin Panel** | http://localhost:8000/admin/ | admin / admin123 |
| **System Status** | http://localhost:8000/api/system/status/ | - |

---

## 📚 Documentation Files

1. **README.md** - Complete project documentation
2. **COMPLETE_SETUP_COMMANDS.md** - Detailed setup guide
3. **API_TESTING_GUIDE.md** - API testing examples
4. **SYSTEM_ARCHITECTURE.md** - System diagrams

---

## 🐛 Common Issues & Solutions

### Issue: "Module not found"
```bash
pip install django djangorestframework django-cors-headers
```

### Issue: "Port 8000 is already in use"
```bash
python manage.py runserver 8080
```

### Issue: "No migrations to apply"
```bash
python manage.py makemigrations --empty passenger_agent
python manage.py makemigrations
python manage.py migrate
```

### Issue: Database errors
```bash
# Delete database and start fresh
del db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

---

## 🎨 Project Structure

```
multi-agent-taxi/
├── venv/                    ✓ (Already exists)
├── requirements.txt         ✓ (Already exists)
├── manage.py               ← Created in step 3
├── taxi_system/            ← Created in step 3
│   ├── settings.py        ← Update in step 4
│   └── urls.py            ← Update in step 5
├── passenger_agent/        ← Created in step 3
│   ├── models.py          ← Copy in step 5
│   ├── agent.py           ← Copy in step 5
│   └── admin.py           ← Copy in step 5
├── driver_agent/           ← Created in step 3
│   ├── models.py          ← Copy in step 5
│   ├── agent.py           ← Copy in step 5
│   └── admin.py           ← Copy in step 5
├── billing_agent/          ← Created in step 3
│   ├── models.py          ← Copy in step 5
│   ├── agent.py           ← Copy in step 5
│   └── admin.py           ← Copy in step 5
├── coordinator_agent/      ← Created in step 3
│   └── agent.py           ← Copy in step 5
└── api_gateway/            ← Created in step 3
    ├── views.py           ← Copy in step 5
    ├── urls.py            ← Copy in step 5
    └── tests.py           ← Copy in step 5
```

---

## 🎯 Complete Workflow Test

Once everything is set up, test the complete flow:

```bash
# 1. Check system status
curl http://localhost:8000/api/system/status/

# 2. Request a ride
curl -X POST http://localhost:8000/api/passenger/request-ride/ ^
  -H "Content-Type: application/json" ^
  -d "{\"passenger_id\": 1, \"pickup\": \"Downtown\", \"dropoff\": \"Airport\"}"

# Note the ride_id from response (e.g., ride_id: 1)

# 3. Match driver
curl -X POST http://localhost:8000/api/coordinator/match-driver/ ^
  -H "Content-Type: application/json" ^
  -d "{\"ride_id\": 1, \"pickup_lat\": 33.6844, \"pickup_lng\": 73.0479}"

# Note the driver_id from response

# 4. Driver accepts
curl -X POST http://localhost:8000/api/driver/accept-ride/ ^
  -H "Content-Type: application/json" ^
  -d "{\"driver_id\": 1, \"ride_id\": 1}"

# 5. Complete ride
curl -X POST http://localhost:8000/api/driver/complete-ride/ ^
  -H "Content-Type: application/json" ^
  -d "{\"driver_id\": 1, \"ride_id\": 1}"

# 6. Calculate fare
curl -X POST http://localhost:8000/api/billing/calculate/ ^
  -H "Content-Type: application/json" ^
  -d "{\"ride_id\": 1}"

# Note the billing_id from response

# 7. Process payment
curl -X POST http://localhost:8000/api/billing/process-payment/ ^
  -H "Content-Type: application/json" ^
  -d "{\"billing_id\": 1, \"payment_method\": \"credit_card\"}"

# Note the receipt_number from response

# 8. Get receipt
curl http://localhost:8000/api/billing/receipt/RCP-XXXXXXXX/
```

---

## ✅ Checklist

- [ ] Virtual environment activated
- [ ] Dependencies installed
- [ ] Django project created
- [ ] Apps created
- [ ] settings.py updated
- [ ] All model files copied
- [ ] All agent files copied
- [ ] API gateway files copied
- [ ] Migrations created and applied
- [ ] Superuser created
- [ ] Sample data created
- [ ] Tests passed
- [ ] Server running
- [ ] API responding

---

## 🆘 Need Help?

1. Check if virtual environment is activated: `(venv)` should show in terminal
2. Verify all files are copied correctly
3. Run tests to check functionality: `python manage.py test`
4. Check Django logs in terminal for error messages
5. Access admin panel to verify data: http://localhost:8000/admin/

---

**🎉 Once all steps are complete, you'll have a fully functional multi-agent taxi system!**