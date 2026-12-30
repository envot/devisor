import sys
import threading
import time

import paho.mqtt.client as mqtt


broker = sys.argv[1]
connected = threading.Event()
messages = {}
messages_changed = threading.Condition()


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code != 0:
        raise RuntimeError('Could not connect to MQTT broker: ' + str(reason_code))
    client.subscribe('#')
    connected.set()


def on_message(client, userdata, message):
    with messages_changed:
        messages[message.topic] = message.payload.decode()
        messages_changed.notify_all()


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

try:
    client.connect(broker, 1883, 60)
    client.loop_start()

    if not connected.wait(15):
        raise AssertionError('Timed out connecting to Mosquitto.')

    def wait_for(topic, expected, timeout=30):
        deadline = time.monotonic() + timeout
        with messages_changed:
            while messages.get(topic) != expected:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    actual = messages.get(topic, '<not received>')
                    raise AssertionError(
                        '{} expected {!r}, received {!r}'.format(
                            topic, expected, actual
                        )
                    )
                messages_changed.wait(remaining)

    devisor_topic = 'devisor/devisor-test'
    wait_for(devisor_topic + '/$state', 'ready')

    client.publish(devisor_topic + '/devices/start/type/set', 'testdevice', qos=1)
    client.publish(devisor_topic + '/devices/start/name/set', 'TestDevice', qos=1)
    client.publish(devisor_topic + '/devices/start/set', 'true', qos=1)

    device_topic = 'testdevice/testdevice'
    wait_for(device_topic + '/$state', 'ready')
    wait_for(device_topic + '/test/message', 'TestDevice is alive')
    print('Received TestDevice output from MQTT.')
finally:
    client.loop_stop()
    client.disconnect()
