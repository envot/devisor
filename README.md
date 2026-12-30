# DeVisor

DEVice SupraVISOR

The [DeVisor](https://gitlab.com/envot/devisor) is a python software to control, monitor and configure devices in an [Environment of Things (EoT)](https://envot.io).

                    __________________________
                    |                        |
                    |          MQTT          |
                    |         Broker         |
                    |________________________|
                     /\      /\         /\
                     /        \          \
                    /          \          \ 
                   /            \          \
              ___ \/_____   ___ \/_____   _\/_______
              |         |   |         |   |         |                                  
              |         |   |         |   |         |                                  
              | DeVisor |<=>| Device1 |   | Device2 |  0 0 0
              |         |   |         |   |         |                                  
              |_________|   |_________|   |_________|                                  
                     /\                     /\ 
                      \=====================/

The program's main section part is communicating with an [MQTT](https://mqtt.org) Broker following the [Homie convention](https://homieiot.github.io/).
For every device, an extra thread with an extra connection to the Broker is created, which can be controlled, monitored and configured via the MQTT Broker.

Start your local python instance:

> python start_devisor.py

Start a docker container:

> docker run --rm envot/devisor

## MQTT integration test

Run the integration test locally before committing (Docker is required):

> ./tests/integration/run.sh

The test starts a temporary Mosquitto broker and DeVisor container, starts the
local `TestDevice` fixture through DeVisor's MQTT interface, and checks its
state and sample output. GitLab CI runs the same script before building the
release image.

## GitLab CI pipeline check

To validate `.gitlab-ci.yml` and simulate job selection before committing,
install and authenticate the GitLab CLI (`glab`), then run:

> ./tests/ci/test_pipeline.sh

Pass a different existing GitLab branch or tag as the first argument when
needed. This checks pipeline creation, but does not execute jobs or publish
images.
