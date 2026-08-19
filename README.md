# CTRL/PANEL

**Brand / Display name:** `CTRL/PANEL`  
**Repository:** `ctrl-panel`

CTRL/PANEL is a modular control-panel platform starting from indoor agave cultivation. It intentionally spans hardware, electrical circuits, fluid routing, Raspberry Pi, Python, camera/logging, mobile/web UI, enclosure design, and product design.

## v1 baseline

```text
                           Wi-Fi / Matter
Raspberry Pi 4 ─────────────────────────────→ Tapo P110M → 100V grow light
      │
      │ I²C BUS
      ├──────── SWITCH MODULE ── MCP23017 ── 3P switches
      ├──────── ANALOG/SENSOR MODULE ── I²C ADC ── knob / soil / sensors
      └──────── POWER/PUMP MODULE ── MCP23017 ── TBD62083APG ── 12V fan/pump

12V actuator power is separate from the I²C bus.
Pi power is separate from the 12V actuator supply.
```

AC100V is never exposed on the DIY perfboard. The grow light is controlled through an enclosed commercial smart plug.

## Start here

1. `AGENTS.md`
2. `docs/00_context/chat-handoff.md`
3. `docs/00_context/current-state.md`
4. `docs/decisions/ADR-0001-baseline-architecture.md`
5. `codex/KICKOFF_PROMPT_JA.md`

Important decisions belong in the repository, not only in chat.

## Operations

- Pi初回構築と実施記録: `docs/software/pi-bring-up.md`
- Piへの通常接続・IP探索・復旧: `docs/operations/pi4-access.md`
- 再現可能なPi設定: `scripts/pi/`
- machine-localな認証情報: `.local/`（Git対象外）
