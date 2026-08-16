# Hardware Drawing and Assembly Package

Status: `WORKING-BASELINE`

Hardware drawings are repository artifacts, not chat-only images. Every perfboard assembly must be reproducible and inspectable without relying on conversation history.

## Tool split

- KiCad schematic is the electrical source of truth: symbols, pin numbers, net names, power domains and connector definitions.
- Coordinate-based SVG/PDF drawings are the soldering source of truth for perfboard placement and wiring.
- A perfboard-specific editor may assist routing, but it does not replace the KiCad schematic or the checked connection table.

## Required files per module

Each module drawing directory contains:

1. `schematic.kicad_sch` and exported `schematic.pdf`.
2. `component-side.svg`: top/component view, not mirrored.
3. `solder-side.svg`: bottom/solder view, explicitly mirrored and prominently labelled.
4. `wire-list.csv`: wire ID, start coordinate/pin, end coordinate/pin, color and notes.
5. `assembly.md`: order of assembly, orientation checks and connector labels.
6. `inspection.md`: unpowered continuity checks, first-power current limit and measured voltages.

## Drawing conventions

- Board holes use stable coordinates: columns `A..` left-to-right and rows `1..` top-to-bottom in the component view.
- Every IC shows reference designator, part number, pin 1 marker and socket outline.
- Every connector shows reference designator, external function and pin 1.
- Nets use names rather than color alone. Minimum names include `3V3`, `5V_PI`, `GND_LOGIC`, `12V_LOAD`, `SDA`, `SCL` and module-specific signals.
- Wire colors are recommendations and never substitute for endpoint labels.
- Component-side and solder-side exports include view direction, board dimensions, revision and date.
- No drawing combines exposed AC100V wiring with DIY perfboard circuitry.

## Verification gates

Before soldering, compare the schematic pinout against the manufacturer datasheet and the physical part marking. Before first power:

- check `3V3` to ground and `12V_LOAD` to ground for shorts;
- confirm every IC supply and ground pin;
- confirm default-OFF pulls and MOSFET orientation;
- confirm TBD62083 clamp/common wiring;
- continuity-check every RJ45/CAT conductor end-to-end;
- prove that `12V_LOAD` is absent from the I²C bus connector;
- power logic first with loads disconnected and record rail voltages.

## Planned directory

```text
docs/hardware/drawings/
  system/
  main/
  switch/
  analog-sensor/
  power-pump/
```

The exact module drawings start only after the delivered parts, perfboard hole count, module pin labels and enclosure constraints have been physically checked.
