import uuid
from django.db import models

class FarmZone(models.Model):
    """Represents a physical area of the farm (FR 2.0)"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, help_text="e.g., 'Zone A - Tomatoes'")
    dimensions = models.CharField(max_length=50, help_text="e.g., '5m x 5m' or '25 sqm'")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Farm Zone"
        verbose_name_plural = "Farm Zones"


class SensorDevice(models.Model):
    """Represents the physical ESP32 environmental sensor (1-to-1 with a zone)"""
    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Offline', 'Offline'),
        ('Faulty', 'Faulty'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    mac_address = models.CharField(max_length=17, unique=True, help_text="e.g., 'A1:B2:C3:D4:E5:F6'")
    # OneToOneField enforces the 1-to-1 relationship: 1 Zone = 1 Environmental Device
    assigned_zone = models.OneToOneField(
        FarmZone, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='sensor_device'
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')

    def __str__(self):
        zone_name = self.assigned_zone.name if self.assigned_zone else "Unassigned"
        return f"Device {self.mac_address} ({zone_name})"


class SensorReading(models.Model):
    """Core telemetry data from the ESP32 (FR 1.0, FR 3.0, NFR 1.0)"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    device = models.ForeignKey(SensorDevice, on_delete=models.CASCADE, related_name='readings')
    zone = models.ForeignKey(FarmZone, on_delete=models.CASCADE, related_name='readings')
    
    temperature = models.FloatField(help_text="Temperature in Celsius (°C)")
    humidity = models.FloatField(help_text="Relative Humidity (%)")
    soil_moisture = models.FloatField(help_text="Soil Moisture Percentage (0-100%)")
    light_intensity = models.IntegerField(help_text="Raw ADC value (0-4095) from LDR")
    timestamp = models.DateTimeField(help_text="Exact time reading was taken (UTC)")

    def __str__(self):
        return f"Reading for {self.zone.name} at {self.timestamp}"

    class Meta:
        # Ensures we can easily query latest readings per zone
        ordering = ['-timestamp'] 
        verbose_name = "Sensor Reading"
        verbose_name_plural = "Sensor Readings"