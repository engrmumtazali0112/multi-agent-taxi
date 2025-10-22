from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from passenger_agent.models import Passenger, RideRequest
from driver_agent.models import Driver
from billing_agent.models import Billing

class MultiAgentTaxiSystemTest(TestCase):
    def setUp(self):
        """Set up test data"""
        self.client = APIClient()
        
        # Create test passenger
        self.passenger_user = User.objects.create_user(
            username='testpassenger',
            password='testpass123'
        )
        self.passenger = Passenger.objects.create(
            user=self.passenger_user,
            phone='+1234567890'
        )
        
        # Create test driver
        self.driver_user = User.objects.create_user(
            username='testdriver',
            password='testpass123'
        )
        self.driver = Driver.objects.create(
            user=self.driver_user,
            phone='+0987654321',
            license_number='DL12345',
            vehicle_number='ABC-123',
            vehicle_type='Sedan',
            current_lat=33.6844,
            current_lng=73.0479,
            status='available',
            rating=4.8
        )
    
    def test_01_request_ride(self):
        """Test: Passenger requests a ride"""
        response = self.client.post('/api/passenger/request-ride/', {
            'passenger_id': self.passenger.id,
            'pickup': '123 Main Street',
            'dropoff': '456 Park Avenue'
        })
        
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()['success'])
        self.assertIn('ride_id', response.json())
        
        print("✓ Test 1 Passed: Ride request created successfully")
    
    def test_02_driver_availability(self):
        """Test: Driver updates availability"""
        response = self.client.post('/api/driver/update-availability/', {
            'driver_id': self.driver.id,
            'status': 'available',
            'location': {
                'lat': 33.7000,
                'lng': 73.0500
            }
        })
        
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()['success'])
        
        print("✓ Test 2 Passed: Driver availability updated")
    
    def test_03_match_driver(self):
        """Test: Coordinator matches driver with passenger"""
        # First create a ride
        ride = RideRequest.objects.create(
            passenger=self.passenger,
            pickup_location='123 Main Street',
            pickup_lat=33.6844,
            pickup_lng=73.0479,
            dropoff_location='456 Park Avenue',
            dropoff_lat=33.7000,
            dropoff_lng=73.0500,
            status='searching'
        )
        
        response = self.client.post('/api/coordinator/match-driver/', {
            'ride_id': ride.id,
            'pickup_lat': ride.pickup_lat,
            'pickup_lng': ride.pickup_lng
        })
        
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()['success'])
        self.assertIn('driver_id', response.json())
        
        print("✓ Test 3 Passed: Driver matched successfully")
    
    def test_04_accept_ride(self):
        """Test: Driver accepts ride"""
        # Create ride and assign driver
        ride = RideRequest.objects.create(
            passenger=self.passenger,
            pickup_location='123 Main Street',
            pickup_lat=33.6844,
            pickup_lng=73.0479,
            dropoff_location='456 Park Avenue',
            dropoff_lat=33.7000,
            dropoff_lng=73.0500,
            status='assigned',
            driver=self.driver
        )
        
        response = self.client.post('/api/driver/accept-ride/', {
            'driver_id': self.driver.id,
            'ride_id': ride.id
        })
        
        self.assertEqual(response.status_code, 200)
        
        print("✓ Test 4 Passed: Driver accepted ride")
    
    def test_05_complete_ride_and_billing(self):
        """Test: Complete ride and generate billing"""
        # Create and complete ride
        ride = RideRequest.objects.create(
            passenger=self.passenger,
            pickup_location='123 Main Street',
            pickup_lat=33.6844,
            pickup_lng=73.0479,
            dropoff_location='456 Park Avenue',
            dropoff_lat=33.7000,
            dropoff_lng=73.0500,
            status='picked_up',
            driver=self.driver
        )
        
        # Complete ride
        response = self.client.post('/api/driver/complete-ride/', {
            'driver_id': self.driver.id,
            'ride_id': ride.id
        })
        
        self.assertEqual(response.status_code, 200)
        
        # Calculate fare
        billing_response = self.client.post('/api/billing/calculate/', {
            'ride_id': ride.id
        })
        
        self.assertEqual(billing_response.status_code, 200)
        self.assertIn('total_fare', billing_response.json())
        
        print("✓ Test 5 Passed: Ride completed and billing calculated")
    
    def test_06_process_payment(self):
        """Test: Process payment and issue receipt"""
        # Create ride and billing
        ride = RideRequest.objects.create(
            passenger=self.passenger,
            pickup_location='123 Main Street',
            pickup_lat=33.6844,
            pickup_lng=73.0479,
            dropoff_location='456 Park Avenue',
            dropoff_lat=33.7000,
            dropoff_lng=73.0500,
            status='completed',
            driver=self.driver
        )
        
        billing = Billing.objects.create(
            ride=ride,
            base_fare=5.00,
            distance_fare=12.50,
            time_fare=7.50,
            total_fare=25.00,
            payment_status='pending'
        )
        
        # Process payment
        response = self.client.post('/api/billing/process-payment/', {
            'billing_id': billing.id,
            'payment_method': 'credit_card'
        })
        
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()['success'])
        self.assertIn('receipt_number', response.json())
        
        print("✓ Test 6 Passed: Payment processed and receipt issued")
    
    def test_07_system_status(self):
        """Test: Get system status"""
        response = self.client.get('/api/system/status/')
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('drivers', data)
        self.assertIn('rides', data)
        self.assertIn('agents', data)
        
        print("✓ Test 7 Passed: System status retrieved")
    
    def test_08_cancel_ride(self):
        """Test: Cancel ride"""
        ride = RideRequest.objects.create(
            passenger=self.passenger,
            pickup_location='123 Main Street',
            pickup_lat=33.6844,
            pickup_lng=73.0479,
            dropoff_location='456 Park Avenue',
            dropoff_lat=33.7000,
            dropoff_lng=73.0500,
            status='searching'
        )
        
        response = self.client.post('/api/coordinator/cancel-ride/', {
            'ride_id': ride.id,
            'cancelled_by': 'passenger'
        })
        
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()['success'])
        
        print("✓ Test 8 Passed: Ride cancelled successfully")