# Raspberry Pi Software
Suggested layers: `drivers → hal → devices → automation → persistence → api`.

High-level automation should call device interfaces (pump/fan/light), not raw GPIO/I²C registers. Mock hardware for development before parts arrive.

First vertical slice: one switch, one sensor, one 12V load, one log record, one API status endpoint.

Pi OS, SSH, Python, I2C, and reboot diagnostics are covered by
[`pi-bring-up.md`](pi-bring-up.md). The 2026-08-16 physical execution results are
recorded there. Routine connection and recovery commands are in
[`../operations/pi4-access.md`](../operations/pi4-access.md).

## v0.1 responsibility split

| Layer | Responsibility | Must not know |
|---|---|---|
| drivers | I²C transactions and chip register semantics | plant policy, UI |
| hal | named digital/analog channels, polarity, mocks, safe initialization | watering schedules |
| devices | switch modes, sensor readings, fan/pump/light commands and limits | HTTP, SQL details |
| automation | OFF/MANUAL/AUTO decisions, interlocks, timeout and stale-data handling | chip registers |
| persistence | samples, state changes, events and alarms with timestamps | GPIO behavior |
| api | validated status/command boundary and error reporting | raw bus access |
| ui | mobile-friendly display and operator commands | hardware access |

v0.1 acceptance requires hardware-free execution with mock drivers, deterministic OFF at startup, command timeouts, stale/invalid sensor handling, and a status endpoint that distinguishes requested state, electrical command state, and observed/unknown physical state.
