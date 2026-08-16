# SWITCH MODULE
v0.1 target: 4 × ON-OFF-ON switches for WATER, LIGHT, FAN and SOIL. Each is labeled OFF/AUTO/ON; the electrically open center position represents AUTO in software. Expansion to eight switches remains possible.

Baseline: MCP23017, 3.3V logic, I²C.

Selected v0.1 learning path: 2×4 matrix using 2 row lines + 4 switch common/column lines = 6 GPIO. Scan one row LOW while the other is Hi-Z; CENTER = neither. Exact pull-up/debounce behavior must be bench-tested.

Three salvaged keyboard/tact keys use three direct MCP23017 inputs as `EVENT_KEY_1..3`. They are initially unassigned; fertilizer logging is the first candidate. With the 2×4 matrix this uses 9 GPIO total and leaves 7.

Future 2×8 expansion uses 10 GPIO for toggles, leaving 6 before event keys. Diodes are optional learning/ghosting experiments, not automatically mandatory.
