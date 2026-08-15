# POWER / PUMP MODULE
Candidate path: `I²C → MCP23017 → TBD62083APG ×2 → 12V loads`.

Potential channels: PUMP1–4, FAN1_SMALL/LARGE, FAN2_SMALL/LARGE, FAN3_SMALL/LARGE, spares.

Before finalizing, verify per-channel current, startup current, total package dissipation, simultaneous channels, temperature rise, inductive clamp path, connector/wire rating, and safe OFF on boot/reset.

Output LEDs are useful here; they indicate electrical output state, not confirmed physical flow/rotation. Prefer a software interlock so multiple pumps do not start simultaneously unless required.
