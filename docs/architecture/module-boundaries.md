# Module Boundaries

The current cross-module function/part/I/O inventory is maintained in `docs/architecture/module-inventory.md`.

## MAIN / Pi
OS, Python runtime, logging, API, network integration, automation decisions, SPI local display and forward-facing operator-approach sensor. The owned OV2640 ESP32-CAM-family module is not a Pi CSI camera and remains inactive pending a compatible endpoint.

## SWITCH
Human digital controls. v0.1 uses MCP23017, four ON-OFF-ON switches in a 2×4 matrix and three direct momentary event keys. Expansion to 2×8 remains possible.

## ANALOG / SENSOR
Two AE-ADS1015 modules, one local MCP23017, four potentiometers, up to three analog soil sensors, one spare analog channel, locally switched soil-sensor power and the physically mounted DHT11.

## POWER / PUMP
12V input, MCP23017, load-driver ICs, pump/fan connectors, output LEDs and the tank-level HC-SR04 cable termination in a dry compartment. The ultrasonic head is mounted above the tank.
