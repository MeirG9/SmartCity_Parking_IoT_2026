"""Generic MQTT Client Wrapper (Paho MQTT V2 compliant) with optional TLS & auth."""

from collections.abc import Callable
from datetime import datetime
from typing import Any

import paho.mqtt.client as mqtt
from icecream import ic
from paho.mqtt.enums import CallbackAPIVersion

from config import (
    BROKER_ADDRESS,
    BROKER_PORT,
    KEEPALIVE,
    MQTT_PASSWORD,
    MQTT_USE_TLS,
    MQTT_USERNAME,
)

ic.configureOutput(prefix=lambda: f'{datetime.now().strftime("%H:%M:%S")} | ')


class MqttClient:
    """Wrapper class for Paho MQTT Client V2."""

    def __init__(self, client_id: str):
        self.client = mqtt.Client(CallbackAPIVersion.VERSION2, client_id=client_id)

        if MQTT_USERNAME:
            self.client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD or None)
        if MQTT_USE_TLS:
            self.client.tls_set()

        self.client.on_connect = self.on_connect
        self.client.on_disconnect = self.on_disconnect
        self.client.on_message = self.on_message

        self.on_msg_received: Callable[[str, str], None] | None = None
        self.on_connected_callback: Callable[[], None] | None = None
        self.connected: bool = False

    def on_connect(
        self,
        client: mqtt.Client,
        userdata: Any,
        flags: Any,
        reason_code: int,
        properties: Any,
    ) -> None:
        if reason_code == 0:
            ic(f"[{client._client_id.decode()}] Connected to broker")
            self.connected = True
            if self.on_connected_callback:
                self.on_connected_callback()
        else:
            ic(f"[{client._client_id.decode()}] Connection failed (code={reason_code})")

    def on_disconnect(
        self,
        client: mqtt.Client,
        userdata: Any,
        disconnect_flags: Any,
        reason_code: int,
        properties: Any,
    ) -> None:
        ic(f"[{client._client_id.decode()}] Disconnected (code={reason_code})")
        self.connected = False

    def on_message(
        self,
        client: mqtt.Client,
        userdata: Any,
        msg: mqtt.MQTTMessage,
    ) -> None:
        try:
            payload = msg.payload.decode("utf-8")
            if self.on_msg_received:
                self.on_msg_received(msg.topic, payload)
        except UnicodeDecodeError as exc:
            ic(f"Error decoding message: {exc}")

    def connect(self) -> None:
        ic(f"Connecting to {BROKER_ADDRESS}:{BROKER_PORT} (TLS={MQTT_USE_TLS})...")
        try:
            self.client.connect(BROKER_ADDRESS, BROKER_PORT, KEEPALIVE)
            self.client.loop_start()
        except OSError as exc:
            ic(f"Fatal connection error: {exc}")

    def disconnect(self) -> None:
        self.client.loop_stop()
        self.client.disconnect()

    def subscribe(self, topic: str) -> None:
        if self.connected:
            self.client.subscribe(topic)
            ic(f"Subscribed to: {topic}")
        else:
            ic(f"Warning: attempted subscribe to {topic} before connection")

    def publish(self, topic: str, message: str) -> None:
        if self.connected:
            self.client.publish(topic, message)
            if "Command" in topic or "Alerts" in topic:
                ic(f"TX: {topic} -> {message}")
