from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from passenger_agent.agent import PassengerAgent
from driver_agent.agent import DriverAgent
from billing_agent.agent import BillingAgent
from coordinator_agent.agent import CoordinatorAgent

# Initialize agents
passenger_agent = PassengerAgent()
driver_agent = DriverAgent()
billing_agent = BillingAgent()
coordinator_agent = CoordinatorAgent()

# ===== PASSENGER ENDPOINTS =====
@api_view(['POST'])
def request_ride(request):
    """Passenger requests a ride"""
    data = request.data
    passenger_id = data.get('passenger_id')
    pickup = data.get('pickup')
    dropoff = data.get('dropoff')
    
    if not all([passenger_id, pickup, dropoff]):
        return Response(
            {'error': 'Missing required fields'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    ride = passenger_agent.process_ride_request(passenger_id, pickup, dropoff)
    
    if ride:
        return Response({
            'success': True,
            'ride_id': ride.id,
            'status': ride.status,
            'message': 'Ride request submitted, searching for drivers...'
        })
    
    return Response(
        {'error': 'Failed to create ride request'},
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['GET'])
def get_ride_status(request, ride_id):
    """Get current ride status"""
    ride_details = passenger_agent.get_ride_details(ride_id)
    
    if ride_details:
        return Response(ride_details)
    
    return Response(
        {'error': 'Ride not found'},
        status=status.HTTP_404_NOT_FOUND
    )

# ===== DRIVER ENDPOINTS =====
@api_view(['POST'])
def update_driver_availability(request):
    """Driver updates availability and location"""
    data = request.data
    driver_id = data.get('driver_id')
    driver_status = data.get('status')
    location = data.get('location')
    
    result = driver_agent.manage_availability(driver_id, driver_status, location)
    
    if result['success']:
        return Response(result)
    
    return Response(result, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def accept_ride(request):
    """Driver accepts ride assignment"""
    data = request.data
    driver_id = data.get('driver_id')
    ride_id = data.get('ride_id')
    
    result = driver_agent.accept_ride(driver_id, ride_id)
    
    if result['success']:
        return Response(result)
    
    return Response(result, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def reject_ride(request):
    """Driver rejects ride assignment"""
    data = request.data
    driver_id = data.get('driver_id')
    ride_id = data.get('ride_id')
    reason = data.get('reason', 'Not specified')
    
    result = driver_agent.reject_ride(driver_id, ride_id, reason)
    return Response(result)

@api_view(['POST'])
def complete_ride(request):
    """Driver completes ride"""
    data = request.data
    driver_id = data.get('driver_id')
    ride_id = data.get('ride_id')
    
    result = driver_agent.complete_ride(driver_id, ride_id)
    
    if result['success']:
        return Response(result)
    
    return Response(result, status=status.HTTP_400_BAD_REQUEST)

# ===== BILLING ENDPOINTS =====
@api_view(['POST'])
def calculate_fare(request):
    """Calculate fare for completed ride"""
    data = request.data
    ride_id = data.get('ride_id')
    
    result = billing_agent.calculate_fare(ride_id)
    
    if result['success']:
        return Response(result)
    
    return Response(result, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def process_payment(request):
    """Process payment for billing"""
    data = request.data
    billing_id = data.get('billing_id')
    payment_method = data.get('payment_method', 'cash')
    
    result = billing_agent.process_payment(billing_id, payment_method)
    
    if result['success']:
        return Response(result)
    
    return Response(result, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_receipt(request, receipt_number):
    """Get receipt details"""
    receipt = billing_agent.get_receipt(receipt_number)
    
    if receipt:
        return Response(receipt)
    
    return Response(
        {'error': 'Receipt not found'},
        status=status.HTTP_404_NOT_FOUND
    )

# ===== COORDINATOR ENDPOINTS =====
@api_view(['POST'])
def match_driver(request):
    """Match passenger with available driver"""
    data = request.data
    ride_id = data.get('ride_id')
    pickup_lat = data.get('pickup_lat')
    pickup_lng = data.get('pickup_lng')
    
    result = coordinator_agent.match_driver(ride_id, pickup_lat, pickup_lng)
    
    if result['success']:
        return Response(result)
    
    return Response(result, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def reassign_ride(request):
    """Reassign ride after driver rejection"""
    data = request.data
    ride_id = data.get('ride_id')
    rejected_driver_id = data.get('rejected_driver_id')
    reason = data.get('reason', 'Not specified')
    
    result = coordinator_agent.reassign_ride(ride_id, rejected_driver_id, reason)
    return Response(result)

@api_view(['POST'])
def cancel_ride(request):
    """Handle ride cancellation"""
    data = request.data
    ride_id = data.get('ride_id')
    cancelled_by = data.get('cancelled_by', 'user')
    
    result = coordinator_agent.handle_cancellation(ride_id, cancelled_by)
    
    if result['success']:
        return Response(result)
    
    return Response(result, status=status.HTTP_400_BAD_REQUEST)

# ===== SYSTEM STATUS =====
@api_view(['GET'])
def system_status(request):
    """Get overall system status"""
    from driver_agent.models import Driver
    from passenger_agent.models import RideRequest
    
    available_drivers = Driver.objects.filter(status='available').count()
    busy_drivers = Driver.objects.filter(status='busy').count()
    pending_rides = RideRequest.objects.filter(status='searching').count()
    active_rides = RideRequest.objects.filter(status__in=['assigned', 'picked_up']).count()
    
    return Response({
        'drivers': {
            'available': available_drivers,
            'busy': busy_drivers,
            'total': available_drivers + busy_drivers
        },
        'rides': {
            'pending': pending_rides,
            'active': active_rides
        },
        'agents': {
            'passenger_agent': 'online',
            'driver_agent': 'online',
            'billing_agent': 'online',
            'coordinator_agent': 'online'
        }
    })