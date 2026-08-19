# ANALOG / SENSOR MODULE
Inputs include four panel potentiometers and up to three soil sensors; one analog channel remains spare. Exact knob functions are TBD.

Selected candidate: AE-ADS1015 ×2 at 3.3V. Module #1 uses A0–A3 for knobs. Module #2 uses A0–A2 for soil1–3 and A3 as spare. Candidate addresses are 0x48/0x49 pending bench verification.

Local digital I/O: MCP23017 ×1, candidate address 0x21. One output controls the soil-sensor high-side power switch; the remaining pins are reserved for future local digital inputs/outputs. A0–A2 must be strapped explicitly and must not float.

Potentiometers are used as voltage dividers; ADC reads the wiper voltage. Owned Capacitive Soil Moisture Sensor V2.0 is analog and requires ADC. Calibrate soil sensors empirically for the actual media.

Soil sensors share a measurement-only switched 3.3V rail. Candidate high-side switch: MTP4835I3 P-channel MOSFET with gate pull-up for default OFF, controlled by the local MCP23017. Verify switched voltage/current at VGS ≈ −3.3V.
