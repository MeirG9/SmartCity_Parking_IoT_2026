import importlib
import sqlite3
import sys
from pathlib import Path

ROOT = str(Path(__file__).resolve().parent.parent)
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def test_config_env_overrides(monkeypatch):
    monkeypatch.setenv("MQTT_BROKER_HOST", "mqtt.internal")
    monkeypatch.setenv("MQTT_BROKER_PORT", "8883")
    monkeypatch.setenv("MQTT_USE_TLS", "true")
    monkeypatch.setenv("PARKING_TOPIC_NAMESPACE", "lot-alpha")
    monkeypatch.setenv("TOTAL_SLOTS", "12")

    import config

    importlib.reload(config)
    assert config.BROKER_ADDRESS == "mqtt.internal"
    assert config.BROKER_PORT == 8883
    assert config.MQTT_USE_TLS is True
    assert config.UNIQUE_ID == "lot-alpha"
    assert config.TOPIC_ROOT == "SmartCity/Parking/lot-alpha/"
    assert config.TOTAL_SLOTS == 12


def test_database_manager_wal_and_insert(tmp_path, monkeypatch):
    db_file = tmp_path / "test_parking.db"
    import config
    import database_manager

    monkeypatch.setattr(config, "DB_NAME", str(db_file))
    monkeypatch.setattr(database_manager, "DB_NAME", str(db_file))

    mgr = database_manager.DatabaseManager()
    mgr.insert_log("SmartCity/Parking/demo/Slots/1/Status", "OCCUPIED", "SENSOR")

    conn = sqlite3.connect(str(db_file))
    mode = conn.execute("PRAGMA journal_mode;").fetchone()[0]
    rows = conn.execute(
        f"SELECT topic, message, event_type FROM {config.TABLE_LOGS}"
    ).fetchall()
    conn.close()

    assert mode.lower() == "wal"
    assert rows == [
        ("SmartCity/Parking/demo/Slots/1/Status", "OCCUPIED", "SENSOR")
    ]
