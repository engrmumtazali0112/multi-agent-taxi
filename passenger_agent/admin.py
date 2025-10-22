# passenger_agent/admin.py
from django.contrib import admin
from .models import Passenger, RideRequest

@admin.register(Passenger)
class PassengerAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'created_at']
    search_fields = ['user__username', 'phone']

@admin.register(RideRequest)
class RideRequestAdmin(admin.ModelAdmin):
    list_display = ['id', 'passenger', 'status', 'driver', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['passenger__user__username', 'pickup_location', 'dropoff_location']

# driver_agent/admin.py
from django.contrib import admin
from .models import Driver

@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ['user', 'vehicle_number', 'status', 'rating', 'created_at']
    list_filter = ['status', 'vehicle_type']
    search_fields = ['user__username', 'vehicle_number', 'license_number']

# billing_agent/admin.py
from django.contrib import admin
from .models import Billing, Receipt

@admin.register(Billing)
class BillingAdmin(admin.ModelAdmin):
    list_display = ['id', 'ride', 'total_fare', 'payment_status', 'created_at']
    list_filter = ['payment_status', 'payment_method']
    search_fields = ['ride__id']

@admin.register(Receipt)
class ReceiptAdmin(admin.ModelAdmin):
    list_display = ['receipt_number', 'billing', 'issued_at']
    search_fields = ['receipt_number']