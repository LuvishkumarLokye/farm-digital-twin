from django.contrib import admin
from .models import FarmZone, SensorDevice, SensorReading

@admin.register(FarmZone)
class FarmZoneAdmin(admin.ModelAdmin):
    list_display = ('name', 'dimensions', 'created_at')
    search_fields = ('name',)

@admin.register(SensorDevice)
class SensorDeviceAdmin(admin.ModelAdmin):
    list_display = ('mac_address', 'assigned_zone', 'status')
    list_filter = ('status',)

@admin.register(SensorReading)
class SensorReadingAdmin(admin.ModelAdmin):
    list_display = ('zone', 'temperature', 'soil_moisture', 'timestamp')
    list_filter = ('zone', 'timestamp')
    date_hierarchy = 'timestamp'