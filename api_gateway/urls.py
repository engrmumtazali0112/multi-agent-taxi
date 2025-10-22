from django.urls import path
from . import views

urlpatterns = [
    # Passenger endpoints
    path('passenger/request-ride/', views.request_ride, name='request_ride'),
    path('passenger/ride-status/<int:ride_id>/', views.get_ride_status, name='get_ride_status'),
    
    # Driver endpoints
    path('driver/update-availability/', views.update_driver_availability, name='update_availability'),
    path('driver/accept-ride/', views.accept_ride, name='accept_ride'),
    path('driver/reject-ride/', views.reject_ride, name='reject_ride'),
    path('driver/complete-ride/', views.complete_ride, name='complete_ride'),
    
    # Billing endpoints
    path('billing/calculate/', views.calculate_fare, name='calculate_fare'),
    path('billing/process-payment/', views.process_payment, name='process_payment'),
    path('billing/receipt/<str:receipt_number>/', views.get_receipt, name='get_receipt'),
    
    # Coordinator endpoints
    path('coordinator/match-driver/', views.match_driver, name='match_driver'),
    path('coordinator/reassign-ride/', views.reassign_ride, name='reassign_ride'),
    path('coordinator/cancel-ride/', views.cancel_ride, name='cancel_ride'),
    
    # System status
    path('system/status/', views.system_status, name='system_status'),
]