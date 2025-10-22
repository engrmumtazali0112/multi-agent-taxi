import openai
import os
from .models import RideRequest, Passenger
from driver_agent.models import Driver
import requests

class PassengerAgent:
    def __init__(self):
        self.agent_name = "Passenger Agent"
        openai.api_key = os.getenv('OPENAI_API_KEY', 'your-api-key-here')
    
    def process_ride_request(self, passenger_id, pickup, dropoff):
        """Process ride request using LLM to validate and format request"""
        
        # LLM prompt to understand and validate the request
        prompt = f"""
        You are a passenger management agent for a taxi service.
        Process this ride request:
        
        Passenger ID: {passenger_id}
        Pickup: {pickup}
        Dropoff: {dropoff}
        
        Validate the request and return a JSON response with:
        - is_valid: boolean
        - pickup_formatted: formatted pickup address
        - dropoff_formatted: formatted dropoff address
        - estimated_distance: estimated distance in km
        - priority: low/medium/high based on route
        """
        
        # Simulate LLM call (replace with actual OpenAI call)
        response = {
            'is_valid': True,
            'pickup_formatted': pickup,
            'dropoff_formatted': dropoff,
            'estimated_distance': 5.2,
            'priority': 'medium'
        }
        
        if response['is_valid']:
            # Create ride request
            ride = RideRequest.objects.create(
                passenger_id=passenger_id,
                pickup_location=response['pickup_formatted'],
                pickup_lat=0.0,  # Would be geocoded
                pickup_lng=0.0,
                dropoff_location=response['dropoff_formatted'],
                dropoff_lat=0.0,
                dropoff_lng=0.0,
                status='searching'
            )
            
            # Search for available drivers
            self.search_drivers(ride)
            
            return ride
        
        return None
    
    def search_drivers(self, ride):
        """Search for available drivers via API call"""
        # Call Coordinator Agent API
        url = "http://localhost:8000/api/coordinator/match-driver/"
        data = {
            'ride_id': ride.id,
            'pickup_lat': ride.pickup_lat,
            'pickup_lng': ride.pickup_lng
        }
        
        try:
            response = requests.post(url, json=data)
            return response.json()
        except Exception as e:
            print(f"Error searching drivers: {e}")
            return None
    
    def update_ride_status(self, ride_id, status):
        """Update ride status"""
        try:
            ride = RideRequest.objects.get(id=ride_id)
            ride.status = status
            ride.save()
            return True
        except RideRequest.DoesNotExist:
            return False
    
    def get_ride_details(self, ride_id):
        """Get ride details for passenger"""
        try:
            ride = RideRequest.objects.get(id=ride_id)
            return {
                'id': ride.id,
                'status': ride.status,
                'pickup': ride.pickup_location,
                'dropoff': ride.dropoff_location,
                'driver': ride.driver.user.username if ride.driver else None
            }
        except RideRequest.DoesNotExist:
            return None