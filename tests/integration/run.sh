#!/bin/sh
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo_root=$(CDPATH= cd -- "$script_dir/../.." && pwd)
suffix=$$
network="devisor-test-$suffix"
broker="devisor-test-broker-$suffix"
app="devisor-test-app-$suffix"

cleanup() {
    docker rm -f "$app" "$broker" >/dev/null 2>&1 || true
    docker network rm "$network" >/dev/null 2>&1 || true
}
trap cleanup EXIT INT TERM

docker build --tag devisor:integration "$repo_root"
docker build --tag devisor-test:integration \
    --file "$script_dir/Dockerfile" "$repo_root"
docker build --tag devisor-test-mosquitto:integration \
    --file "$script_dir/mosquitto.Dockerfile" "$repo_root"

docker network create "$network" >/dev/null
docker run --detach --name "$broker" --network "$network" \
    devisor-test-mosquitto:integration

broker_ready=false
for attempt in $(seq 1 30); do
    if docker exec "$broker" mosquitto_sub -h localhost \
        -t '$SYS/broker/version' -C 1 -W 2 >/dev/null 2>&1; then
        broker_ready=true
        break
    fi
    sleep 1
done
if [ "$broker_ready" != true ]; then
    echo "Mosquitto did not become ready." >&2
    docker logs "$broker" >&2
    exit 1
fi

docker run --detach --name "$app" --network "$network" \
    --entrypoint python devisor-test:integration start_devisor.py \
    -host "$broker" -port 1883 -name devisor-test

if ! docker run --rm --network "$network" --entrypoint python \
    devisor-test:integration /devisor/tests/integration/test_mqtt.py "$broker"; then
    docker logs "$app" >&2
    exit 1
fi
