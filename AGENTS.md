# AGENTS.md — CTRL/PANEL

## Identity
- Brand: `CTRL/PANEL`
- Repo: `ctrl-panel`
- Primary discussion/docs language: Japanese

## Mission
Build a modular, visually intentional small-scale control-panel platform. First target: indoor agave cultivation. Treat hardware, software, electrical, plumbing, UX, safety, and industrial design as first-class areas.

## Read before work
1. `README.md`
2. `docs/00_context/chat-handoff.md`
3. `docs/00_context/current-state.md`
4. `docs/decisions/ADR-0001-baseline-architecture.md`
5. relevant module docs

Do not silently restart settled discussions. If changing a baseline decision, explain why and update/add an ADR.

## Source of truth
- Chat is input, not the source of truth.
- Unknowns are `TBD`; do not guess.
- Track part numbers/links in `docs/hardware/bom.md`.
- Verify part-specific electrical claims against manufacturer datasheets before finalizing.

## Baseline architecture
- Raspberry Pi 4 central controller/server.
- I²C is the main short-distance inter-module bus.
- RJ45/CAT cable may be used as the physical I²C cable; this is NOT Ethernet.
- I²C and 12V actuator power are separate.
- Pi power and 12V actuator power are separate in v1.
- AC100V grow light uses an enclosed smart plug; no exposed mains switching on DIY boards.
- Digital I/O expansion: MCP23017.
- 12V low-side driver: TBD62083APG-class DMOS sink array, subject to current/thermal verification.
- Analog knobs/sensors use an I²C ADC.
- Initial look: LAB/prototype, visible perfboard, enclosed human-interface modules.

## Engineering priorities
1. safety
2. water/electronics separation
3. understandable wiring
4. debuggability
5. modularity
6. visual coherence
7. extensibility
8. component-count optimization

## Hardware workflow
For any hardware change: requirement → signal/power path → voltage/current assumptions → rating verification → BOM → wiring/pinout → risks → software contract.

Always consider motor startup current, inductive clamping, package thermal limits, default OFF behavior, wire/connector rating, pump dry-run, leaks.

## Electrical / mechanical co-design
Hardware is developed as a human–agent co-design loop spanning the physical parts, KiCad assembly model and Blender enclosure model. Do not design the board, panel and enclosure as independent artifacts.

- KiCad is the source of truth for electrical connectivity, pin numbers, board/perfboard geometry, mounting-hole locations and component placement coordinates.
- Blender Python + JSON under `cad/` is the source of truth for the printable enclosure, replaceable faceplate, board tray, fasteners, clearances and industrial-design details. See `docs/hardware/enclosure-cad.md`.
- Potentiometers, toggle switches, displays, connectors, boards and other panel parts must use a shared part ID across the BOM, KiCad and CAD assets.
- Prefer manufacturer STEP/WRL models and mechanical drawings. If unavailable, create a simplified clearance envelope from a manufacturer drawing; if that is unavailable, use caliper measurements from the owned physical part. Record the provenance and verification state. Do not present a photo-derived or guessed envelope as verified geometry.
- Store reusable mechanical assets under `cad/parts/<part-id>/`, including source/provenance notes, verified dimensions and the model or deterministic generator. Keep downloaded licensing/redistribution limits in mind.
- Use millimeters and document the origin, axes and panel datum for every exchanged board or component model. Component coordinates must be reproducible rather than aligned by eye.
- Export or reconstruct the KiCad board/component assembly as a mechanical reference, then check it against the Blender enclosure for hole alignment, connector access, terminal and wire clearance, tool access, switch travel, nut/washer seating and assembly/removal paths.
- Feed enclosure constraints back into KiCad placement and wiring before freezing either side. A visually successful render is not dimensional verification.
- Before ordering a full enclosure, print or fabricate a thin hole-check panel and test it with the actual switches, potentiometers, displays and fasteners.
- Any mismatch found during physical fit must update the measured-part record, KiCad placement where applicable, Blender parameters and assembly documentation together.

## Software workflow
Separate: drivers → HAL → devices → automation → persistence → API/UI. Hardware register details must not leak into high-level automation logic.

## Safety rule
Never design exposed AC100V switching on open perfboard in the watering system.
