# Module Inventory — v0.1 Working Configuration

Status: `WORKING-BASELINE`
Date: `2026-08-16`

This document is the index of **which module owns each function, interface, and physical part**. Detailed electrical values and wiring remain in the linked hardware documents and BOM.

## System overview

| Module / external unit | Primary responsibility | Power domain | Main interface |
|---|---|---|---|
| MAIN / Pi | central service, automation, persistence, API/UI, local display, operator-approach sensing and network integrations | Pi USB-C / 3.3V logic | I²C bus, SPI display, GPIO sensors, Wi-Fi |
| SWITCH BOX | persistent OFF/AUTO/ON modes and momentary event keys | I²C 3.3V logic | MCP23017 |
| ANALOG / SENSOR BOX | knobs, soil sensors, analog acquisition and switched sensor power | I²C 3.3V logic | AE-ADS1015 ×2 + MCP23017 ×1 |
| POWER / PUMP BOX | 12V power distribution and low-side load outputs | separate 12V load supply + 3.3V logic reference | MCP23017 → TBD62083APG ×2 |
| LIGHT / smart plug | enclosed AC100V grow-light switching | commercial enclosed AC100V domain | Wi-Fi / supported local integration |
| TANK / PLANT AREA | tank level, soil probes, tubing, plant-side fan and water endpoints | sensor wiring / plumbing / 12V loads | module-specific cabling |

AC100V conductors never enter a DIY module. Separate Pi and 12V supplies share only the documented logic reference required by the non-isolated low-side driver circuit.

## MAIN / Pi

### Functions
- Raspberry Pi 4 is the always-on controller/server.
- Owns drivers, HAL, devices, automation, persistence, API/UI and alarms.
- May capture still images/timelapse after a Raspberry-Pi-compatible camera is selected.
- Integrates the enclosed Tapo P110M without exposing mains wiring.
- Provides the root of the short-distance I²C module bus.
- Owns the local panel display and the forward-facing operator-approach sensor.

### Physical parts
- Raspberry Pi 4 and appropriate USB-C power supply (owned).
- Current MAIN display candidate: photographed `1.69" TFT V1.1`, ST7789V3, 240×280, 8-pin SPI breakout. Use 3.3 V only until its exact carrier specification and BLK circuit are verified. See `docs/hardware/main-module.md`.
- HC-SR04 ×1 facing the operator zone. It detects an object within a configured range; it does not identify a human.
- OV2640 24-pin ESP32-CAM-family camera module (owned, 40mm / 68-degree variant) is not treated as a Raspberry Pi CSI camera. It remains inactive unless a compatible ESP32-CAM carrier/bridge is adopted.
- TM1637 four-digit 0.36-inch white seven-segment module (owned) is an optional maintenance/status display, not required for v0.1 operation.
- microSD / storage and network connection (exact operational setup TBD).
- I²C panel connector for BUS OUT (final connector implementation TBD).

## SWITCH BOX

See `docs/hardware/switch-module.md`.

### Fixed v0.1 controls

| Control | OFF | AUTO | ON |
|---|---|---|---|
| WATER | watering prohibited | automatic watering subject to all interlocks | request one bounded manual watering cycle |
| LIGHT | forced off | scheduled/automatic control | forced on |
| FAN | forced off | automatic/scheduled control | forced continuous operation |
| SOIL | sensor power and sampling off | periodic measurement | continuous/high-rate measurement |

WATER ON is an edge-triggered request, not an unlimited pump command. The pump stops at its local duration/volume bound and cannot retrigger until the switch leaves ON.

### Event keys
- Three salvaged keyboard/tact keys are direct momentary MCP23017 inputs.
- Logical names are `EVENT_KEY_1..3` until assigned.
- Candidate use: fertilizer-applied event, acknowledgement, manual capture or future operator event.
- Event assignment is software/configuration; the physical labels remain replaceable during v0.1.

### GPIO budget

| Use | MCP23017 pins |
|---|---:|
| 2×4 switch matrix rows | 2 |
| four switch columns | 4 |
| three direct event keys | 3 |
| remaining | 7 |

### Physical parts
- MCP23017-E/SP ×1 and 28-pin socket ×1.
- ON-OFF-ON, SPDT, center-off panel toggles ×4 purchased and used; the initial order has no spare.
- Salvaged keyboard/tact switches ×3.
- 0.1µF decoupling capacitor, wiring, pull/debounce parts and panel labels.
- I²C panel connectors for BUS IN and BUS OUT (final implementation TBD).

## ANALOG / SENSOR BOX

See `docs/hardware/analog-sensor-module.md`.

### Channel allocation

| ADC | Channel | v0.1 assignment |
|---|---|---|
| AE-ADS1015 #1 | A0–A3 | four panel potentiometers |
| AE-ADS1015 #2 | A0–A2 | soil sensor 1–3 |
| AE-ADS1015 #2 | A3 | spare analog input |

Candidate I²C addresses are `0x48` and `0x49`, subject to bench verification against the module address configuration.

### Sensor power
- The three soil sensors share one switched 3.3V rail.
- Candidate high-side element: MTP4835I3 P-channel MOSFET ×1, with two spares purchased.
- ANALOG/SENSOR owns a local MCP23017. One output drives the soil-power MOSFET gate; no raw control wire crosses from another box.
- Gate pull-up keeps sensor power OFF while its control is Hi-Z/reset.
- MTP4835I3 operation at VGS ≈ −3.3V must be verified by measuring load current and switched-rail voltage before freeze.

### Physical parts
- AE-ADS1015 ×2, 2.54mm headers/sockets and local decoupling.
- MCP23017-E/SP ×1, 28-pin socket ×1 and 0.1µF local decoupling.
- Panel potentiometers ×4 and knobs; exact values/mechanics TBD.
- Capacitive Soil Moisture Sensor V2.0 ×1 initially, up to ×3 (owned/candidate count to confirm).
- MTP4835I3 ×1 used / ×3 purchased; gate pull-up and optional series resistor.
- Three-wire sensor connectors/terminals, analog wiring and labels.
- I²C panel connectors for BUS IN and BUS OUT (final implementation TBD).

### Sensor ownership
- DHT11 temperature/humidity sensor is physically mounted with the environmental sensors. Its timing endpoint is direct Pi GPIO for the first bench test or a future local MCU; do not assume MCP23017 timing is sufficient.

## POWER / PUMP BOX

See `docs/hardware/power-pump-module.md` and `docs/hardware/plumbing.md`.

### Candidate output allocation

| Output group | Installed/test target |
|---|---:|
| PUMP | WP310B-120 ×1 initially |
| FAN_SMALL | 12V 30×30×10mm ×3 |
| FAN_LARGE | San Cooler 92 ×3 |
| future pump/spare | remaining driver channels; final mapping TBD |

### Physical parts
- M120200-A010JP 12V/2A supply ×1 and MJ-179PH 2.1mm jack ×1.
- MCP23017-E/SP ×1 and 28-pin socket ×1.
- TBD62083APG ×2 and 18-pin sockets ×2.
- WP310B-120 ×1, 30mm fans ×3 and 92mm fans ×3.
- 2P terminals, local bulk/decoupling capacitors, wire protection and output-state LEDs.
- Tubing, retention, drip/leak containment and tank hardware (TBD after physical fit).
- I²C panel connector for BUS IN (final implementation TBD).
- HC-SR04 ×1 mounted above the tank, with electronics and cable termination kept in the dry side of the enclosure. Its 5V ECHO must be level-shifted; pulse timing uses direct Pi GPIO for the first bench test or a future local MCU, not MCP23017.

The 12V/2A supply does not authorize simultaneous operation of every purchased load. Startup current, package loss and temperature must establish the allowed concurrency table first.

## LIGHT / smart plug

### Functions and parts
- TP-Link Tapo P110M candidate ×1 controls the commercial AC100V grow light.
- Pi integration records requested, reported and unknown/unreachable states separately.
- No exposed AC100V switching, relays or wiring are built into the perfboard modules.

## Common bus and enclosure interfaces

- Electrical bus: short-distance 3.3V I²C, no 12V actuator power.
- Physical connector: RJ45/CAT remains a candidate and is **NOT Ethernet**.
- Bench phase: seven purchased LAN-connector DIP kits may be used to validate pinout, pull-ups and cable length.
- Box phase: prefer panel-mount/keystone connectors; exact part and cutout are TBD.
- Four boxes in a linear daisy-chain require six panel ports: 1 + 2 + 2 + 1.
- All ports require prominent `CTRL/PANEL I²C BUS — NOT ETHERNET` labeling.

### Candidate I²C address allocation

| Address | Device | Module |
|---|---|---|
| `0x20` | MCP23017 | SWITCH |
| `0x21` | MCP23017 | ANALOG/SENSOR local digital I/O / soil-power enable |
| `0x22` | MCP23017 | POWER/PUMP |
| `0x48` | AE-ADS1015 #1 | ANALOG/SENSOR knobs |
| `0x49` | AE-ADS1015 #2 | ANALOG/SENSOR soil inputs |

These are candidate assignments. Freeze them only after documenting MCP23017 A0–A2 straps, ADS1015 ADDR straps and an actual-bus scan. Unused MCP23017 address pins must not float.

## Open module-assignment decisions

- Exact knob functions and potentiometer mechanical specification.
- Long-term DHT11 and tank HC-SR04 endpoint/timing strategy: direct Pi wiring for bench versus a local Pico-class acquisition node.
- Panel-mount RJ45/keystone product, pinout, pull-up ownership and tested cable limit.
- Exact POWER/PUMP output map and allowable simultaneous loads.
- Exact seller/product reference, carrier VCC range and BLK electrical behavior for the ST7789V3 MAIN display candidate; freeze only after a 3.3 V bench test.
- Whether the owned TM1637 module remains a bench diagnostic tool or becomes a local maintenance display.
