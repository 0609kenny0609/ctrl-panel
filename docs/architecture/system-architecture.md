# System Architecture

```mermaid
flowchart LR
    PI[Raspberry Pi 4]
    SW[MCP23017\nSWITCH]
    ADC[I2C ADC\nANALOG/SENSOR]
    SIO[MCP23017\nANALOG/SENSOR DIGITAL]
    SPWR[Pch MOSFET\nSOIL POWER]
    OUT[MCP23017\nPOWER]
    DRV[TBD62083APG x2]
    LOADS[12V Fans / Pumps]
    PLUG[Tapo P110M]
    LIGHT[100V Grow Light]
    PI <-->|I2C| SW
    PI <-->|I2C| ADC
    PI <-->|I2C| SIO
    SIO --> SPWR
    PI -->|I2C| OUT
    OUT --> DRV --> LOADS
    PI -->|Wi-Fi / supported local control| PLUG --> LIGHT
```

Power domains: Pi USB-C / 3.3V logic, separate 12V actuator domain, enclosed AC100V smart-plug domain.

## v0.1 minimum vertical slice

```mermaid
flowchart LR
    UI[Local responsive UI] --> API[Local API]
    API --> AUTO[Device / automation layer]
    AUTO --> HAL[HAL with safe defaults]
    HAL -->|I²C| SW[MCP23017\n1 physical switch]
    HAL -->|I²C| ADC[I²C ADC\n1 sensor channel]
    HAL -->|I²C| OUT[MCP23017\n1 output]
    OUT --> DRV[TBD62083APG\n1 channel]
    DRV --> FAN[12V fan]
    AUTO --> LOG[(Local log)]

    PI_PWR[Pi power] -.-> UI
    PI_PWR -.-> HAL
    P12[Separate 12V supply] -.-> FAN
```

The logic ground reference required by the low-side driver must be documented in the wiring diagram even though Pi power and 12V load power are separate supplies. Separation means separate supply rails; it does not automatically mean galvanic isolation.

Pump, plumbing, tank level, camera, and smart-plug light control are v0.1 follow-on integrations after their individual verification gates. No AC100V conductor enters a DIY module.
