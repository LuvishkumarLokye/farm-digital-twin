# Farm Digital Twin - Data Dictionary

This document defines the exact data types, units, and constraints for every field in our database. This ensures the ESP32, Django backend, and Frontend all speak the exact same language.

### 1. `FarmZone`
| Field Name | Data Type | Constraints | Unit / Format | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | UUID | Primary Key | UUID v4 | Unique identifier for the zone. |
| `name` | String | Max 100 chars | Text | e.g., "Zone A - Tomatoes" |
| `dimensions` | String | Max 50 chars | Text | e.g., "5m x 5m" or "25 sqm" |
| `created_at` | DateTime | Auto-generated | ISO 8601 (UTC) | When the zone was added to the system. |

### 2. `SensorDevice` (Environmental ESP32)
| Field Name | Data Type | Constraints | Unit / Format | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | UUID | Primary Key | UUID v4 | Unique identifier for the device. |
| `mac_address` | String | Unique, Max 17 | MAC Address | e.g., "A1:B2:C3:D4:E5:F6" (Stable identity). |
| `assigned_zone_id`| UUID | Foreign Key, Unique| UUID v4 | Links to `FarmZone.id`. **Unique** enforces 1 device = 1 zone. |
| `status` | String | Max 20 | Enum-like | "Active", "Offline", "Faulty". |

### 3. `SensorReading` (The core telemetry data)
| Field Name | Data Type | Constraints | Unit / Format | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | UUID | Primary Key | UUID v4 | Unique reading ID. |
| `device_id` | UUID | Foreign Key | UUID v4 | Which ESP32 sent this. |
| `zone_id` | UUID | Foreign Key | UUID v4 | Which zone this belongs to. |
| `temperature` | Float | Required | **Celsius (°C)** | e.g., 24.5 |
| `humidity` | Float | Required | **Percentage (%)** | e.g., 65.2 |
| `soil_moisture` | Float | Required | **Percentage (0-100%)**| *Note: ESP32 will convert raw ADC to 0-100% before sending.* |
| `light_intensity` | Integer | Required | **Raw ADC (0-4095)** | *Note: LDR raw value. Not calibrated to Lux.* |
| `timestamp` | DateTime | Required | ISO 8601 (UTC) | Exact time the reading was taken on the ESP32. |

### 4. `WaterFlowDevice` (The shared flow sensor)
| Field Name | Data Type | Constraints | Unit / Format | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | UUID | Primary Key | UUID v4 | Unique identifier. |
| `mac_address` | String | Unique | MAC Address | The MAC of the ESP32 reading the flow sensor. |
| `status` | String | Max 20 | Enum-like | "Active", "Offline". |

### 5. `IrrigationSession` (Manual watering tracking)
| Field Name | Data Type | Constraints | Unit / Format | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | UUID | Primary Key | UUID v4 | Unique session ID. |
| `zone_id` | UUID | Foreign Key | UUID v4 | The zone being watered. |
| `event_type` | String | Required | Enum-like | "Manual" or "Simulation". |
| `started_at` | DateTime | Required | ISO 8601 (UTC) | When farmer clicked "Start Irrigation". |
| `ended_at` | DateTime | Nullable | ISO 8601 (UTC) | When farmer clicked "Stop". |
| `total_volume_liters`| Float | Nullable | **Liters (L)** | Total water calculated by flow sensor during this session. |

### 6. `MoisturePreference` (Farmer's rules)
| Field Name | Data Type | Constraints | Unit / Format | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | UUID | Primary Key | UUID v4 | Unique rule ID. |
| `zone_id` | UUID | Foreign Key | UUID v4 | The zone this rule applies to. |
| `target_moisture_min`| Float | Required | **Percentage (%)** | e.g., 40.0 (Alert if drops below this). |
| `target_moisture_max`| Float | Required | **Percentage (%)** | e.g., 60.0 (Stop watering if above this). |
| `effective_date` | DateTime | Auto-generated | ISO 8601 (UTC) | When this rule was created/updated. |