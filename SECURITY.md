# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability, please report it privately via GitHub Security Advisories (**Security → Report a vulnerability**) rather than opening a public issue.

## Deployment Security Notes

- The default broker (`broker.hivemq.com:1883`) is a **public, unencrypted demo broker** intended only for local experimentation.
- For real deployments, configure a private MQTT broker with TLS (`MQTT_USE_TLS=true`, port `8883`), authentication (`MQTT_USERNAME` / `MQTT_PASSWORD`), and a unique `PARKING_TOPIC_NAMESPACE` via environment variables (never commit `.env`).
