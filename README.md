# Smart City: Autonomous Parking System

[![CI](https://github.com/MeirG9/SmartCity_Parking_IoT_2026/actions/workflows/ci.yml/badge.svg)](https://github.com/MeirG9/SmartCity_Parking_IoT_2026/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Event-driven smart parking simulation built with **Python**, **MQTT (Paho Client V2)**, **SQLite (WAL mode)**, and **PyQt5** operator and sensor emulator GUIs.

---

## Architecture

```mermaid
flowchart LR
    Sim["Parking Emulators (PyQt5)"] -->|"Slots/+/Status, Entrance/Button"| Broker["MQTT Broker (TLS optional)"]
    Broker --> Ctrl["Logic Controller"]
    Ctrl -->|"Gate/Command, Signage/Text, Alerts"| Broker
    Ctrl --> DB["SQLite (WAL Mode)"]
    Broker --> GUI["Operator Dashboard (PyQt5)"]
```

- **Parking Emulators (`parking_emulators.py`)** — simulates 4 ultrasonic slot sensors, an entry request button, gate feedback, and digital signage.
- **Logic Controller (`logic_controller.py`)** — subscribes to sensor topics, enforces capacity rules, commands the gate and signage, and logs events to SQLite.
- **Database Manager (`database_manager.py`)** — SQLite persistence configured with `PRAGMA journal_mode=WAL;` for concurrent stability.
- **Operator Dashboard (`parking_gui.py`)** — thread-safe PyQt5 interface displaying real-time occupancy, alerts, and event logs.

---

## Quick Start

```bash
git clone https://github.com/MeirG9/SmartCity_Parking_IoT_2026.git
cd SmartCity_Parking_IoT_2026

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env       # Optional: configure private broker / TLS / namespace
```

Run the 3 components in separate terminals:

```bash
# 1. Logic controller & SQLite logger
python logic_controller.py

# 2. Operator GUI dashboard
python parking_gui.py

# 3. Hardware emulator panel
python parking_emulators.py
```

---

## Configuration & Security

All broker settings are configurable via environment variables (see [.env.example](.env.example)):

| Variable | Default | Description |
| :--- | :--- | :--- |
| `MQTT_BROKER_HOST` | `broker.hivemq.com` | MQTT broker hostname |
| `MQTT_BROKER_PORT` | `1883` | Broker port (`8883` recommended with TLS) |
| `MQTT_USE_TLS` | `false` | Enable TLS (`true` for production brokers) |
| `MQTT_USERNAME` / `MQTT_PASSWORD` | `""` | Optional broker authentication |
| `PARKING_TOPIC_NAMESPACE` | `demo-lot-01` | Isolated topic root per deployment |
| `PARKING_DB_PATH` | `smart_parking.db` | SQLite database file path |

> See [SECURITY.md](SECURITY.md) for deployment hardening guidelines.

---

## Testing

```bash
PYTHONPATH=. pytest -v tests
```

---

## Dashboard Preview

![Smart Parking System Dashboard](Screenshot%202026-01-28%20095635.png)

## License

Released under the [MIT License](LICENSE).
