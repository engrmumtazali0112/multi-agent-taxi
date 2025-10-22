# Multi-Agent Taxi System - API Testing Guide

## Base URL
```
http://localhost:8000/api/
```

## Testing Flow (Using cURL or Postman)

### 1. Check System Status
```bash
curl -X GET http://localhost:8000/api/system/status/
```

### 2. Request a Ride (Passenger Agent)
```bash
curl -X POST http://localhost:8000/api/passenger/request-ride/ \
  -H "Content-Type: application/json" \
  -d '{
    "passenger_id": 1,
    "pickup": "Downtown Plaza, Main Street",
    "dropoff": "Airport Terminal 1"
  }'
```

**Response:**
```json
{
  "success": true,
  "ride_id": 1,
  "status": "searching",
  "message": "Ride request submitted, searching for drivers..."
}
```

### 3. Update Driver Availability (Driver Agent)
```bash
curl -X POST http://localhost:8000/api/driver/update-availability/ \
  -H "Content-Type: application/json" \
  -d '{
    "driver_id": 1,
    "status": "available",
    "location": {
      "lat": 33.6844,
      "lng": 73.0479
    }
  }'
```

### 4. Match Driver with Passenger (Coordinator Agent)
```bash
curl -X POST http://localhost:8000/api/coordinator/match-driver/ \
  -H "Content-Type: application/json" \
  -d '{
    "ride_id": 1,
    "pickup_lat": 33.6844,
    "pickup_lng": 73.0479
  }'
```

**Response:**
```json
{
  "success": true,
  "driver_id": 1,
  "driver_name": "driver_mike",
  "distance": 2.5,
  "vehicle": "ABC-123"
}
```

### 5. Driver Accepts Ride (Driver Agent)
```bash
curl -X POST http://localhost:8000/api/driver/accept-ride/ \
  -H "Content-Type": application/json" \
  -d '{
    "driver_id": 1,
    "ride_id": 1
  }'
```

### 6. Check Ride Status (Passenger Agent)
```bash
curl -X GET http://localhost:8000/api/passenger/ride-status/1/
```

**Response:**
```json
{
  "id": 1,
  "status": "assigned",
  "pickup": "Downtown Plaza, Main Street",
  "dropoff": "Airport Terminal 1",
  "driver": "driver_mike"
}
```

### 7. Complete Ride (Driver Agent)
```bash
curl -X POST http://localhost:8000/api/driver/complete-ride/ \
  -H "Content-Type: application/json" \
  -d '{
    "driver_id": 1,
    "ride_id": 1
  }'
```

### 8. Calculate Fare (Billing Agent)
```bash
curl -X POST http://localhost:8000/api/billing/calculate/ \
  -H "Content-Type: application/json" \
  -d '{
    "ride_id": 1
  }'
```

**Response:**
```json
{
  "success": true,
  "billing_id": 1,
  "total_fare": 25.0,
  "breakdown": {
    "base": 5.0,
    "distance": 12.5,
    "time": 7.5
  }
}
```

### 9. Process Payment (Billing Agent)
```bash
curl -X POST http://localhost:8000/api/billing/process-payment/ \
  -H "Content-Type: application/json" \
  -d '{
    "billing_id": 1,
    "payment_method": "credit_card"
  }'
```

**Response:**
```json
{
  "success": true,
  "message": "Payment processed",
  "receipt_number": "RCP-A1B2C3D4"
}
```

### 10. Get Receipt (Billing Agent)
```bash
curl -X GET http://localhost:8000/api/billing/receipt/RCP-A1B2C3D4/
```

**Response:**
```json
{
  "receipt_number": "RCP-A1B2C3D4",
  "ride_id": 1,
  "passenger": "john_doe",
  "driver": "driver_mike",
  "pickup": "Downtown Plaza, Main Street",
  "dropoff": "Airport Terminal 1",
  "total_fare": 25.0,
  "payment_method": "credit_card",
  "issued_at": "2025-10-22T10:30:00Z"
}
```

## Alternative: Driver Rejects Ride

### Reject Ride (Driver Agent)
```bash
curl -X POST http://localhost:8000/api/driver/reject-ride/ \
  -H "Content-Type: application/json" \
  -d '{
    "driver_id": 1,
    "ride_id": 1,
    "reason": "Too far from current location"
  }'
```

### Reassign Ride (Coordinator Agent)
```bash
curl -X POST http://localhost:8000/api/coordinator/reassign-ride/ \
  -H "Content-Type: application/json" \
  -d '{
    "ride_id": 1,
    "rejected_driver_id": 1,
    "reason": "Driver rejected"
  }'
```

## Cancel Ride Flow

```bash
curl -X POST http://localhost:8000/api/coordinator/cancel-ride/ \
  -H "Content-Type: application/json" \
  -d '{
    "ride_id": 1,
    "cancelled_by": "passenger"
  }'
```

## Postman Collection

Import this JSON into Postman for easy testing:

```json
{
  "info": {
    "name": "Multi-Agent Taxi System",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Passenger - Request Ride",
      "request": {
        "method": "POST",
        "header": [{"key": "Content-Type", "value": "application/json"}],
        "body": {
          "mode": "raw",
          "raw": "{\n  \"passenger_id\": 1,\n  \"pickup\": \"Downtown Plaza\",\n  \"dropoff\": \"Airport\"\n}"
        },
        "url": "http://localhost:8000/api/passenger/request-ride/"
      }
    },
    {
      "name": "System Status",
      "request": {
        "method": "GET",
        "url": "http://localhost:8000/api/system/status/"
      }
    }
  ]
}
```

## Testing with Python Requests

```python
import requests

BASE_URL = "http://localhost:8000/api"

# 1. Request ride
response = requests.post(f"{BASE_URL}/passenger/request-ride/", json={
    "passenger_id": 1,
    "pickup": "Downtown Plaza",
    "dropoff": "Airport Terminal"
})
print(response.json())

# 2. Check system status
response = requests.get(f"{BASE_URL}/system/status/")
print(response.json())
```

## Expected Agent Communication Flow

```
[User/Client]
     ↓ (Request Ride)
[API Gateway]
     ↓
[Passenger Agent] → Validates request
     ↓ (Search drivers)
[Coordinator Agent] → Matches driver
     ↓ (Assign)
[Driver Agent] → Accept/Reject
     ↓ (Accept)
[Driver Agent] → Complete ride
     ↓ (Trigger billing)
[Billing Agent] → Calculate fare
     ↓ (Process payment)
[Billing Agent] → Issue receipt
```