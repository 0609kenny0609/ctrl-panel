# I²C Bus
Status: `DESIGN-DRAFT`

Purpose: one common short-distance control bus between modules.

Candidate physical medium: RJ45 + short CAT5e/CAT6. This is **not Ethernet**.

Candidate concept: SDA paired with GND, SCL paired with GND; remaining conductors for 3.3V/additional GND/spares. Exact pinout is TBD. Do not carry 12V actuator current on this bus in v1.

Preferred physical layout: daisy-chain BUS IN/BUS OUT connectors, electrically one shared bus. Do not close a ring.

Open: exact pinout, pull-up placement/value, cable length, interrupt line, connector labeling/keying. Consider prominent `I²C BUS — NOT ETHERNET` marking.
