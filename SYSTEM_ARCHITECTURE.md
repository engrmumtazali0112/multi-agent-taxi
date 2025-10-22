# System Architecture Diagram

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    CLIENT APPLICATIONS                       │
│         (Web App / Mobile App / API Consumers)              │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                     API GATEWAY                              │
│              (REST API - Port 8000)                          │
│                                                              │
│  Routes:                                                     │
│  • /api/passenger/*     → Passenger Agent                   │
│  • /api/driver/*        → Driver Agent                      │
│  • /api/billing/*       → Billing Agent                     │
│  • /api/coordinator/*   → Coordinator Agent                 │
└─────────────────────────────────────────────────────────────┘
       │             │              │              │
       ▼             ▼              ▼              ▼
┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐
│Passenger │  │  Driver  │  │ Billing  │  │ Coordinator  │
│  Agent   │  │  Agent   │  │  Agent   │  │    Agent     │
│          │  │          │  │          │  │              │
│ 🤖 LLM   │  │ 🤖 LLM   │  │ 🤖 LLM   │  │   🤖 LLM     │
└──────────┘  └──────────┘  └──────────┘  └──────────────┘
       │             │              │              │
       └─────────────┴──────────────┴──────────────┘
                         │
                         ▼
              ┌──────────────────┐
              │   DATABASE       │
              │   (SQLite)       │
              │                  │
              │  Tables:         │
              │  - Passengers    │
              │  - Drivers       │
              │  - RideRequests  │
              │  - Billing       │
              │  - Receipts      │
              └──────────────────┘
```

## Agent Communication Flow

### Scenario: Passenger Requests a Ride

```
[Passenger] ──1. POST /request-ride──> [API Gateway]
                                              │
                                              ▼
                                    [Passenger Agent]
                                    🤖 LLM validates request
                                              │
                                              ▼
                                    Creates RideRequest
                                         (Status: searching)
                                              │
                        ┌─────────────────────┴─────────────────────┐
                        │                                             │
                        ▼                                             ▼
            5. Ride in progress                           [Passenger]
              (Status: picked_up)                    Gets notifications
                        │
                        ▼
            6. POST /complete-ride/ ──> [Driver Agent]
                                              │
                                              ▼
                                    Updates ride status
                                    (Status: completed)
                                              │
                                              ▼
            7. POST /calculate-fare/ ──> [Billing Agent]
                                         🤖 LLM calculates
                                         - Base fare
                                         - Distance fare
                                         - Time fare
                                         - Surge pricing
                                              │
                                              ▼
                                    Creates Billing record
                                              │
                                              ▼
            8. POST /process-payment/ ──> [Billing Agent]
                                              │
                                              ▼
                                    Processes payment
                                    Issues receipt
                                              │
                                              ▼
            9. GET /receipt/<number>/ ──> Returns receipt to passenger
```

## Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                      USER REQUEST                            │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
            ┌───────────────────────────────┐
            │   API Gateway (views.py)      │
            │   - Route validation          │
            │   - Request parsing           │
            └───────────────────────────────┘
                            │
                            ▼
            ┌───────────────────────────────┐
            │   Agent (agent.py)            │
            │   - LLM processing            │
            │   - Business logic            │
            │   - Decision making           │
            └───────────────────────────────┘
                            │
                ┌───────────┴───────────┐
                ▼                       ▼
    ┌───────────────────┐   ┌───────────────────┐
    │ Database Models   │   │  External APIs    │
    │ (models.py)       │   │  (Other Agents)   │
    │ - Save data       │   │  - HTTP requests  │
    │ - Query data      │   │  - RESTful calls  │
    └───────────────────┘   └───────────────────┘
                │                       │
                └───────────┬───────────┘
                            ▼
            ┌───────────────────────────────┐
            │   Response (JSON)             │
            │   - Success/Failure           │
            │   - Data payload              │
            │   - Status codes              │
            └───────────────────────────────┘
                            │
                            ▼
            ┌───────────────────────────────┐
            │   CLIENT APPLICATION          │
            └───────────────────────────────┘
```

## Database Schema

```
┌──────────────────────┐
│   User (Django)      │
├──────────────────────┤
│ id (PK)              │
│ username             │
│ email                │
│ password             │
└──────────────────────┘
        │
        ├───────────────────────────┐
        │                           │
        ▼                           ▼
┌──────────────────┐    ┌──────────────────┐
│   Passenger      │    │   Driver         │
├──────────────────┤    ├──────────────────┤
│ id (PK)          │    │ id (PK)          │
│ user_id (FK)     │    │ user_id (FK)     │
│ phone            │    │ phone            │
│ created_at       │    │ license_number   │
└──────────────────┘    │ vehicle_number   │
        │               │ vehicle_type     │
        │               │ current_lat      │
        │               │ current_lng      │
        │               │ status           │
        │               │ rating           │
        │               └──────────────────┘
        │                       │
        ▼                       │
┌──────────────────┐            │
│  RideRequest     │◄───────────┘
├──────────────────┤
│ id (PK)          │
│ passenger_id (FK)│
│ driver_id (FK)   │
│ pickup_location  │
│ pickup_lat       │
│ pickup_lng       │
│ dropoff_location │
│ dropoff_lat      │
│ dropoff_lng      │
│ status           │
│ created_at       │
│ updated_at       │
└──────────────────┘
        │
        ▼
┌──────────────────┐
│   Billing        │
├──────────────────┤
│ id (PK)          │
│ ride_id (FK)     │
│ base_fare        │
│ distance_fare    │
│ time_fare        │
│ total_fare       │
│ payment_status   │
│ payment_method   │
│ created_at       │
│ paid_at          │
└──────────────────┘
        │
        ▼
┌──────────────────┐
│   Receipt        │
├──────────────────┤
│ id (PK)          │
│ billing_id (FK)  │
│ receipt_number   │
│ issued_at        │
└──────────────────┘
```

## Agent Responsibilities Matrix

| Agent | LLM Function | Inputs | Outputs | External APIs Called |
|-------|-------------|--------|---------|---------------------|
| **Passenger Agent** | Validate & format ride requests | User request, location | RideRequest object | Coordinator Agent |
| **Driver Agent** | Evaluate ride acceptance | Driver location, ride details | Accept/Reject decision | None |
| **Billing Agent** | Calculate dynamic pricing | Distance, time, demand | Fare breakdown | None |
| **Coordinator Agent** | Match optimal driver | All drivers, passenger location | Best driver match | Driver Agent |

## API Request/Response Flow

### Example: Complete Ride Flow

```
1. REQUEST RIDE
   POST /api/passenger/request-ride/
   Body: {
     "passenger_id": 1,
     "pickup": "Downtown",
     "dropoff": "Airport"
   }
   Response: {
     "success": true,
     "ride_id": 1,
     "status": "searching"
   }

2. MATCH DRIVER
   POST /api/coordinator/match-driver/
   Body: {
     "ride_id": 1,
     "pickup_lat": 33.6844,
     "pickup_lng": 73.0479
   }
   Response: {
     "success": true,
     "driver_id": 1,
     "driver_name": "driver_mike",
     "distance": 2.5,
     "vehicle": "ABC-123"
   }

3. DRIVER ACCEPTS
   POST /api/driver/accept-ride/
   Body: {
     "driver_id": 1,
     "ride_id": 1
   }
   Response: {
     "success": true,
     "message": "Ride accepted"
   }

4. COMPLETE RIDE
   POST /api/driver/complete-ride/
   Body: {
     "driver_id": 1,
     "ride_id": 1
   }
   Response: {
     "success": true,
     "message": "Ride completed"
   }

5. CALCULATE FARE
   POST /api/billing/calculate/
   Body: {
     "ride_id": 1
   }
   Response: {
     "success": true,
     "billing_id": 1,
     "total_fare": 25.0,
     "breakdown": {
       "base": 5.0,
       "distance": 12.5,
       "time": 7.5
     }
   }

6. PROCESS PAYMENT
   POST /api/billing/process-payment/
   Body: {
     "billing_id": 1,
     "payment_method": "credit_card"
   }
   Response: {
     "success": true,
     "receipt_number": "RCP-A1B2C3D4"
   }

7. GET RECEIPT
   GET /api/billing/receipt/RCP-A1B2C3D4/
   Response: {
     "receipt_number": "RCP-A1B2C3D4",
     "ride_id": 1,
     "passenger": "john_doe",
     "driver": "driver_mike",
     "total_fare": 25.0,
     "issued_at": "2025-10-22T10:30:00Z"
   }
```

## LLM Integration Points

```
┌─────────────────────────────────────────────────────────┐
│                  LLM Decision Points                     │
└─────────────────────────────────────────────────────────┘

1. PASSENGER AGENT
   ┌──────────────────────────────────────┐
   │ LLM Task: Request Validation         │
   │                                      │
   │ Input: Raw user request              │
   │ Process: Understand intent, validate │
   │ Output: Structured ride request      │
   └──────────────────────────────────────┘

2. COORDINATOR AGENT
   ┌──────────────────────────────────────┐
   │ LLM Task: Smart Matching             │
   │                                      │
   │ Input: Available drivers, location   │
   │ Process: Score & rank drivers        │
   │ Output: Best driver recommendation   │
   └──────────────────────────────────────┘

3. DRIVER AGENT
   ┌──────────────────────────────────────┐
   │ LLM Task: Accept/Reject Decision     │
   │                                      │
   │ Input: Ride details, driver state    │
   │ Process: Evaluate profitability      │
   │ Output: Accept or reject with reason │
   └──────────────────────────────────────┘

4. BILLING AGENT
   ┌──────────────────────────────────────┐
   │ LLM Task: Dynamic Pricing            │
   │                                      │
   │ Input: Distance, time, demand        │
   │ Process: Calculate optimal fare      │
   │ Output: Fare breakdown               │
   └──────────────────────────────────────┘
```

## File Organization

```
multi-agent-taxi/
│
├── taxi_system/              # Django project
│   ├── settings.py          # Configuration
│   ├── urls.py              # Main URL routing
│   └── wsgi.py              # WSGI config
│
├── passenger_agent/          # Agent 1
│   ├── models.py            # Data: Passenger, RideRequest
│   ├── agent.py             # Logic: LLM-powered agent
│   ├── admin.py             # Admin interface
│   └── migrations/          # Database migrations
│
├── driver_agent/             # Agent 2
│   ├── models.py            # Data: Driver
│   ├── agent.py             # Logic: LLM-powered agent
│   ├── admin.py             # Admin interface
│   └── migrations/          # Database migrations
│
├── billing_agent/            # Agent 3
│   ├── models.py            # Data: Billing, Receipt
│   ├── agent.py             # Logic: LLM-powered agent
│   ├── admin.py             # Admin interface
│   └── migrations/          # Database migrations
│
├── coordinator_agent/        # Agent 4
│   ├── agent.py             # Logic: Orchestration
│   ├── models.py            # Data: (if needed)
│   └── migrations/          # Database migrations
│
└── api_gateway/              # API Layer
    ├── views.py             # API endpoints (calls agents)
    ├── urls.py              # URL routing
    ├── tests.py             # Automated tests
    └── management/          # Management commands
        └── commands/
            └── create_sample_data.py
```

## Technology Stack Details

```
┌─────────────────────────────────────────┐
│         Technology Layers                │
├─────────────────────────────────────────┤
│ Frontend (Future)                        │
│ • React / Vue.js                         │
│ • Mobile: React Native                   │
├─────────────────────────────────────────┤
│ API Layer                                │
│ • Django REST Framework                  │
│ • CORS Headers                           │
├─────────────────────────────────────────┤
│ Business Logic                           │
│ • Django Apps (Agents)                   │
│ • OpenAI GPT-4 / DeepSeek               │
├─────────────────────────────────────────┤
│ Database                                 │
│ • SQLite (dev)                           │
│ • PostgreSQL (production)                │
├─────────────────────────────────────────┤
│ Task Queue (Future)                      │
│ • Celery                                 │
│ • Redis                                  │
├─────────────────────────────────────────┤
│ Infrastructure                           │
│ • Docker (containerization)              │
│ • Nginx (web server)                     │
│ • Gunicorn (WSGI server)                 │
└─────────────────────────────────────────┘
```

This architecture demonstrates a true multi-agent system where each agent operates independently and communicates via REST APIs, making it scalable and maintainable!────────┴─────────────────────┐
                        │                                             │
                        ▼                                             ▼
            2. POST /match-driver/                          [Database]
                        │                                    Saves ride
                        ▼
            [Coordinator Agent]
            🤖 LLM finds best driver
            - Calculate distances
            - Check ratings
            - Smart matching
                        │
                        ▼
            3. Assigns driver to ride
              (Status: assigned)
                        │
                        ▼
            4. POST /accept-ride/ ──> [Driver Agent]
                                      🤖 LLM decides accept/reject
                                              │
                                              ▼
                                      Updates driver status
                                      (Status: busy)
                                              │
                        ┌─────────────