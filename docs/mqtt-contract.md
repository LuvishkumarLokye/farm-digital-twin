# MQTT Messaging Contract

This document defines the exact topics and JSON payloads used for communication between the ESP32 devices and the Django backend via the MQTT Broker.

## 1. Topic Structure
We use a hierarchical, device-centric topic structure to ensure scalability and clear routing.

- **Telemetry (Environmental Sensors):** `farm/device/{mac_address}/telemetry`
- **Water Flow (Shared Sensor):** `farm/device/{mac_address}/flow`
- **Backend Commands (e.g., Start Irrigation):** `farm/device/{mac_address}/command`

*(Note: `{mac_address}` is the unique MAC address of the ESP32, e.g., `A1:B2:C3:D4:E5:F6`)*

---

## 2. JSON Payload Schemas

### A. Environmental Telemetry Payload
*Published by the ESP32 every X seconds (e.g., 60s).*
```json
{
  "schema_version": "1.0",
  "device_mac": "A1:B2:C3:D4:E5:F6",
  "timestamp": "2026-12-02T10:00:00Z",
  "readings": {
    "temperature_c": 24.5,
    "humidity_pct": 65.2,
    "soil_moisture_pct": 45.0,
    "light_adc": 1024
  }
}



{
  "schema_version": "1.0",
  "device_mac": "A1:B2:C3:D4:E5:F6",
  "timestamp": "2026-12-02T10:05:00Z",
  "zone_id": "550e8400-e29b-41d4-a716-446655440000",
  "readings": {
    "flow_rate_lpm": 2.5,
    "total_volume_liters": 15.0,
    "session_active": true
  }
}



{
  "command": "start_irrigation",
  "zone_id": "550e8400-e29b-41d4-a716-446655440000",
  "timestamp": "2026-12-02T10:04:55Z"
}