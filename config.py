"""Global configuration for Smart City Parking IoT system."""

import os

# MQTT Broker Settings (override via environment variables / .env)
BROKER_ADDRESS: str = os.getenv("MQTT_BROKER_HOST", "broker.hivemq.com")
BROKER_PORT: int = int(os.getenv("MQTT_BROKER_PORT", "1883"))
MQTT_USE_TLS: bool = os.getenv("MQTT_USE_TLS", "false").lower() == "true"
MQTT_USERNAME: str = os.getenv("MQTT_USERNAME", "")
MQTT_PASSWORD: str = os.getenv("MQTT_PASSWORD", "")
KEEPALIVE: int = int(os.getenv("MQTT_KEEPALIVE", "60"))

# Topic Structure & Isolation
UNIQUE_ID: str = os.getenv("PARKING_TOPIC_NAMESPACE", "demo-lot-01")
TOPIC_ROOT: str = f"SmartCity/Parking/{UNIQUE_ID}/"

# Sensors (Producers)
TOPIC_SLOT_STATUS: str = TOPIC_ROOT + "Slots/+/Status"
TOPIC_SLOT_BASE: str = TOPIC_ROOT + "Slots/"

# Actuators (Input)
TOPIC_ENTRY_BUTTON: str = TOPIC_ROOT + "Entrance/Button"

# Actuators (Output)
TOPIC_GATE_COMMAND: str = TOPIC_ROOT + "Gate/Command"
TOPIC_GATE_FEEDBACK: str = TOPIC_ROOT + "Gate/Feedback"
TOPIC_SIGNAGE: str = TOPIC_ROOT + "Signage/Text"

# System Alerts
TOPIC_ALERTS: str = TOPIC_ROOT + "System/Alerts"

# Database Configuration
DB_NAME: str = os.getenv("PARKING_DB_PATH", "smart_parking.db")
TABLE_LOGS: str = "system_logs"

# Logic Constants
TOTAL_SLOTS: int = int(os.getenv("TOTAL_SLOTS", "4"))
GATE_OPEN_DURATION: int = int(os.getenv("GATE_OPEN_DURATION_MS", "3000"))
