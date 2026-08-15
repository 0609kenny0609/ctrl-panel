# Chat Handoff — CTRL/PANEL

## Origin
Indoor agave cultivation in an open-door closet/shelf. Initial needs: water, airflow, 100V grow light control, logging, smartphone access, camera, and a visible/intentional control-panel aesthetic.

## Central controller
Use Raspberry Pi 4 as the always-on controller/server. Pi Zero/Pico are owned but not v1 central controllers.

## AC100V grow light
Do not bring bare mains onto the open DIY perfboard. Candidate enclosed smart plug: TP-Link Tapo P110M (Matter, power monitoring candidate).

## 12V actuators
Separate 12V supply. Candidate supply: 12V/2A. Candidate pump: WP310B-120 diaphragm pump. Candidate fans: 12V 30mm and 92mm. Discussion explored small/large fan ×3 positions = six independently controllable fan outputs.

## Driver evolution
Discussion progressed from GPIO → discrete MOSFET → 74HC595 → transistor array → I²C GPIO expander. Current direction: MCP23017 for GPIO expansion; TBD62083APG-class 8ch DMOS low-side sink drivers for 12V loads. Thermal/current limits must be verified, especially pumps.

## Module concept
1. MAIN / Pi
2. SWITCH
3. ANALOG / SENSOR
4. POWER / PUMP

Shared low-speed bus: I²C. Candidate physical connector: RJ45/CAT cable used only as a convenient multi-core cable, not Ethernet. Candidate lines: 3.3V, GND, SDA, SCL, spare conductors. 12V actuator power is separate.

## Switch module
Up to 8 ON-OFF-ON three-position toggles. Simple implementation uses 2 GPIO per switch (16 total). Learning-oriented implementation uses a 2×8 matrix: two shared row lines (UP/DOWN), eight switch common/column lines, scan rows, infer center when neither active. Diodes may be experimented with for matrix behavior.

## Analog/sensors
Owned Arduino-kit parts include HC-SR04, DHT11, Capacitive Soil Moisture Sensor V2.0, potentiometers, LEDs/resistors/capacitors, PN2222A, 74HC595, L293D, servo, stepper, buzzer, contact sensor. Soil sensor is analog; Pi has no ADC. Direction: I²C ADC. MCP3008 was discussed but is SPI; I²C ADC better matches the modular bus.

## Tank level
HC-SR04 above the tank. Calibrate FULL/EMPTY distances. Beware 5V ECHO when interfacing directly to 3.3V logic.

## Plumbing
WP310B-120 drawing suggested ~φ6 mm nipple. Soft/silicone tubing around ID 6 mm is a candidate pending fit. Aesthetically preferred future layout: tank → one tidy suction line → manifold in pump module → multiple pumps → independent outputs. Must validate restriction, air ingress, priming, backflow, simultaneous operation.

## LEDs
Avoid LED overload. SWITCH quiet; ANALOG knob-centric; POWER can show output-state LEDs. An electrical output LED does not prove water flow/fan rotation.

## Visual directions
- LAB/prototype: visible perfboard
- Modular Synth: black/aluminum, knobs, toggles, small LEDs
- Industrial: control-panel/instrument language
- Flat Pop/Home: friendly, minimal, pastel/neutral
- Aquarium: clean, subdued, water-adjacent

## Software
Pi should own hardware abstraction, automation, logging, camera jobs, smart-plug integration, API/UI. Mobile/web displays current state, histories, watering events, tank level, camera/timelapse, manual and AUTO states.

## Deferred
Servo fan sweep, stepper/LM-guide camera slider, distributed Pico nodes, CAN/RS-485/Ethernet, custom PCB, productization.
