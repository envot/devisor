FROM eclipse-mosquitto:2

COPY tests/integration/mosquitto.conf /mosquitto/config/mosquitto.conf
