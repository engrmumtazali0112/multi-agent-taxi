# 🚕 Multi-Agent Taxi Ride Sharing System

A sophisticated taxi ride-sharing platform powered by **LLM-based intelligent agents** that communicate via RESTful APIs. Each agent manages specific domain responsibilities using AI-driven decision making.

## 🎯 Project Overview

This system demonstrates a working multi-agent architecture where:
- **Each agent is powered by an LLM** for intelligent decision-making
- **Agents communicate via REST APIs** (not direct function calls)
- **Microservices-style architecture** with clear separation of concerns
- **Django backend** with Django REST Framework

## 🤖 Agent Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     API GATEWAY                          │
│            (Central Orchestration Layer)                 │
└─────────────────────────────────────────────────────────┘
           │         │         │         │
    ┌──────┴──┐  ┌──┴───┐  ┌──┴────┐  ┌┴─────────┐
    │Passenger│  │Driver│  │Billing│  │Coordinator│
    │  Agent  │  │Agent │  │ Agent │  │   Agent   │
    └─────────┘  └──────┘  └───────┘  └───────────┘
```

### 1. **Passenger Agent** 🧑‍💼
- Receives and validates ride requests from users
- Searches for available drivers
- Tracks ride status and updates users
- Uses LLM to understand and format user requests

### 2. **Driver Agent** 🚗
- Manages driver profiles and availability
- Makes intelligent decisions to accept/reject rides
- Updates current location and status
- Uses LLM to evaluate ride profitability

### 3. **Billing Agent** 💰
- Calculates fares based on distance and time
- Implements dynamic pricing (surge multiplier)
- Processes payments
- Issues receipts
- Uses LLM for intelligent pricing strategies

### 4. **Coordinator Agent** 🎯
- Matches passengers with optimal drivers
- Handles ride reassignments
- Manages cancellations
- Resolves conflicts
- Uses LLM for smart driver-passenger matching

## 🛠️ Technology Stack

- **Backend**: Django 4.2.7
- **API**: Django REST Framework 3.14.0
- **Database**: SQLite (default), PostgreSQL (production)
- **Task Queue**: Celery 5.3.4 + Redis 5.0.1
- **LLM Integration**: OpenAI API (GPT-4o, DeepSeek, etc.)
- **Testing**: pytest 7.4.3, pytest-django 4.7.0

## 📁 Project Structure

```
multi-agent-taxi/
├── taxi_system/           # Django project settings
├── passenger_agent/       # Passenger management module
│   ├── models.py         # Passenger, RideRequest models
│   ├── agent.py          # LLM-powered agent logic
│   └── admin.py          # Admin interface
├── driver_agent/          # Driver management module
│   ├── models.py         # Driver model
│   ├── agent.py          # LLM-powered agent logic
│   └── admin.py          # Admin interface
├── billing_agent/         # Billing management module
│   ├── models.py         # Billing, Receipt models
│   ├── agent.py          # LLM-powered agent logic
│   └── admin.py          # Admin interface
├── coordinator_agent/     # Orchestration module
│   ├── agent.py          # LLM-powered coordinator
│   └── models.py         # Coordinator models
├── api_gateway/           # REST API endpoints
│   ├── views.py          # API view functions
│   ├── urls.py           # URL routing
│   └── tests.py          # Comprehensive tests
└── requirements.txt       # Python dependencies
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (already created)

### Installation

```bash
# 1. Activate virtual environment
.\venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create Django apps (if not exists)
django-admin startproject taxi_system .
python manage.py startapp passenger_agent
python manage.py startapp driver_agent
python manage.py startapp billing_agent
python manage.py startapp coordinator_agent
python manage.py startapp api_gateway

# 4. Run migrations
python manage.py makemigrations
python manage.py migrate

# 5. Create superuser
python manage.py createsuperuser

# 6. Create sample data
python manage.py create_sample_data

# 7. Run tests
python manage.py test

# 8. Start server
python manage.py runserver
```

### Access Points

- **API**: http://localhost:8000/api/
- **Admin Panel**: http://localhost:8000/admin/
- **API Documentation**: See API_TESTING_GUIDE.md

## 📡 API Endpoints

### Passenger Endpoints
```
POST   /api/passenger/request-ride/
GET    /api/passenger/ride-status/<ride_id>/
```

### Driver Endpoints
```
POST   /api/driver/update-availability/
POST   /api/driver/accept-ride/
POST   /api/driver/reject-ride/
POST   /api/driver/complete-ride/
```

### Billing Endpoints
```
POST   /api/billing/calculate/
POST   /api/billing/process-payment/
GET    /api/billing/receipt/<receipt_number>/
```

### Coordinator Endpoints
```
POST   /api/coordinator/match-driver/
POST   /api/coordinator/reassign-ride/
POST   /api/coordinator/cancel-ride/
```

### System Endpoints
```
GET    /api/system/status/
```

## 🧪 Testing

### Run All Tests
```bash
python manage.py test
```

### Run Specific Test
```bash
python manage.py test api_gateway.tests.MultiAgentTaxiSystemTest.test_01_request_ride
```

### Test Coverage
- Ride request creation ✓
- Driver availability management ✓
- Driver-passenger matching ✓
- Ride acceptance/rejection ✓
- Ride completion ✓
- Fare calculation ✓
- Payment processing ✓
- Receipt generation ✓
- Ride cancellation ✓
- System status monitoring ✓

## 🔄 Complete Workflow Example

### 1. Passenger Requests Ride
```bash
curl -X POST http://localhost:8000/api/passenger/request-ride/ \
  -H "Content-Type: application/json" \
  -d '{
    "passenger_id": 1,
    "pickup": "Downtown Plaza",
    "dropoff": "Airport Terminal 1"
  }'
```

### 2. System Finds Available Driver
```bash
curl -X POST http://localhost:8000/api/coordinator/match-driver/ \
  -H "Content-Type: application/json" \
  -d '{
    "ride_id": 1,
    "pickup_lat": 33.6844,
    "pickup_lng": 73.0479
  }'
```

### 3. Driver Accepts Ride
```bash
curl -X POST http://localhost:8000/api/driver/accept-ride/ \
  -H "Content-Type: application/json" \
  -d '{
    "driver_id": 1,
    "ride_id": 1
  }'
```

### 4. Driver Completes Ride
```bash
curl -X POST http://localhost:8000/api/driver/complete-ride/ \
  -H "Content-Type: application/json" \
  -d '{
    "driver_id": 1,
    "ride_id": 1
  }'
```

### 5. System Calculates Fare
```bash
curl -X POST http://localhost:8000/api/billing/calculate/ \
  -H "Content-Type: application/json" \
  -d '{"ride_id": 1}'
```

### 6. Process Payment
```bash
curl -X POST http://localhost:8000/api/billing/process-payment/ \
  -H "Content-Type: application/json" \
  -d '{
    "billing_id": 1,
    "payment_method": "credit_card"
  }'
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file:
```
OPENAI_API_KEY=your-openai-api-key
DJANGO_SECRET_KEY=your-secret-key
DEBUG=True
REDIS_URL=redis://localhost:6379
```

### LLM Configuration
Update in respective agent files:
```python
openai.api_key = os.getenv('OPENAI_API_KEY')
```

## 📊 Sample Data

The system comes with sample users:

**Passengers:**
- john_doe (password: password123)
- jane_smith (password: password123)
- bob_wilson (password: password123)

**Drivers:**
- driver_mike (password: password123)
- driver_sarah (password: password123)
- driver_alex (password: password123)

## 🎓 Key Features

✅ **LLM-Powered Decision Making**: Each agent uses AI for intelligent decisions
✅ **RESTful Communication**: Agents communicate via HTTP APIs
✅ **Scalable Architecture**: Easy to add new agents or features
✅ **Comprehensive Testing**: Full test coverage with automated tests
✅ **Admin Interface**: Django admin for easy data management
✅ **Real-time Status**: Track rides and drivers in real-time
✅ **Dynamic Pricing**: AI-based fare calculation
✅ **Smart Matching**: Intelligent driver-passenger pairing

## 📝 Future Enhancements

- [ ] Real-time WebSocket updates
- [ ] Google Maps integration for accurate geocoding
- [ ] Mobile app (React Native)
- [ ] Payment gateway integration (Stripe)
- [ ] Advanced analytics dashboard
- [ ] Multi-language support
- [ ] Rating and review system
- [ ] Ride sharing (multiple passengers)

## 🤝 Contributing

This is a project for demonstration purposes. Feel free to fork and customize!

## 📄 License

MIT License - feel free to use this code for learning and development.

## 👨‍💻 Author

Created as a demonstration of multi-agent LLM systems with Django.

## 📞 Support

For issues or questions:
- Check COMPLETE_SETUP_COMMANDS.md for detailed setup
- Review API_TESTING_GUIDE.md for API documentation
- Run tests to verify installation

---

**Built with** ❤️ **using Django, DRF, and LLMs**
