# Kickoff Review — 2026-08-15

## Repository review

The repository is documentation-first and already separates context, architecture, hardware, software, design, safety, decisions, and roadmap. The documents agree on the v1 baseline. There is no application scaffold yet, which is appropriate for this kickoff phase.

The working folder currently has no `.git` directory and no `.github` issue templates. Consequently, kickoff issues are specified in `docs/issues/v0.1-issues.md` rather than created in a tracker.

## Confirmed baseline

- Raspberry Pi 4 is the central controller/server.
- Modules use a short-distance I²C bus; RJ45/CAT is only a candidate physical cable and is not Ethernet.
- Pi power, 12V actuator power, and enclosed AC100V smart-plug domains are distinct.
- MCP23017 is the digital expansion baseline; an I²C ADC handles analog inputs.
- A TBD62083APG-class low-side stage is the 12V driver candidate, pending rating verification.
- AC100V switching is never exposed on DIY perfboard.
- The initial appearance is a visible LAB prototype, subject to water/electronics separation.

## Tentative and unresolved

Part selection remains open for the ADC and several mechanical/electrical interfaces. The I²C pinout and pull-ups, switch scan topology, exact load count, plumbing topology, smart-plug integration, display/PIR, and mobile framework are not frozen. These are tracked in `current-state.md` and the issue candidates.

## Electrical verification

The critical chain is load current → driver channel/package loss → clamp path → connector/wire rating → supply capacity. No pump channel should be finalized until startup current and thermal behavior are supported by a manufacturer datasheet or controlled measurement. The I²C bus also needs a cable-capacitance/pull-up test with the actual topology. HC-SR04 ECHO and analog sensor outputs must not exceed 3.3V-side input limits.

## Safety risks

- Water leaks or condensation reaching exposed electronics.
- Pump remaining on after a process crash, bus fault, or stale sensor value.
- Outputs briefly turning on while Pi/MCP23017 pins initialize or reset.
- Driver overheating or supply/connector overload during motor startup or simultaneous loads.
- Inductive energy lacking a verified clamp return path.
- Pump dry-run, siphoning, backflow, loose tubing, or an uncontained leak.
- RJ45 I²C being mistaken for Ethernet or connected to incompatible equipment.
- Remote control being exposed beyond the intended local network without authentication.

## v0.1 minimum

The first integrated milestone is Pi boot → one sensor → one three-position control → MCP23017/driver/12V fan → event log → local status/control UI. Pump, light, tank level, and camera remain v0.1 scope only as gated follow-ons; they must not block the first safe vertical slice.

## Task split

### Before parts arrive

- Freeze logical channel names, addresses, OFF/MANUAL/AUTO semantics, and failure behavior.
- Choose an ADC from documented voltage/range/channel/address requirements.
- Draft wiring/pinout with explicit grounds, pull-ups, decoupling, clamps, and default-OFF resistors.
- Build only the software contracts, mocks, state machine, persistence schema, and acceptance tests.
- Prepare current, temperature, I²C, leak, dry-run, and reboot test procedures.

### After parts arrive

- Record exact markings/revisions and verify datasheets against delivered parts.
- Measure fan and pump steady/startup current with one load at a time.
- Bench-test one driver channel, clamp path, and temperature under bounded conditions.
- Characterize the actual I²C cable/topology and confirm reset/bus-fault OFF behavior.
- Fit and leak-test tubing outside the electronics area before plant integration.
- Integrate the vertical slice, then add pump and smart-plug control only after their gates pass.
