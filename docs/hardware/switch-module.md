# SWITCH MODULE
Target: up to 8 × ON-OFF-ON switches, likely OFF/AUTO/ON semantics.

Baseline: MCP23017, 3.3V logic, I²C.

Option A: direct 16 inputs (simple/debuggable).

Option B: 2×8 matrix (educational): 2 row lines + 8 switch common/columns = 10 GPIO, leaving 6. Scan UP then DOWN; CENTER = neither. Exact LOW/Hi-Z/pull-up method must be tested. Diodes are optional learning/ghosting experiments, not automatically mandatory.
