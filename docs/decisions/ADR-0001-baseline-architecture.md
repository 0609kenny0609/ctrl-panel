# ADR-0001 — Baseline Modular Architecture
Status: `Accepted as v1 baseline`  
Date: `2026-08-15`

## Context
Approaches explored: direct GPIO → discrete transistor logic → 74HC595/165 → I²C expanders → distributed MCU nodes.

## Decision
v1 uses Pi 4 + I²C module bus + MCP23017 digital I/O + I²C ADC + external 12V driver + separate 12V power + commercial smart plug for AC100V + visible LAB perfboard prototype.

## Why
Modules are close, update rates low, addressable devices share few wires, and the architecture stays modular without consuming Pi GPIOs.

## Consequences
Positive: cleaner boundaries, fewer Pi GPIO dependencies, easy module addition. Negative: I²C bus integrity/address management, bus faults can affect multiple modules, driver stage still required, not suitable for long runs without redesign.

## Future trigger
For multi-meter/multi-shelf expansion, reconsider RS-485, CAN, Ethernet, or distributed Pico/MCU nodes.
