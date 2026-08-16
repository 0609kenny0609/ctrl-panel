# MAIN / Pi Module

Status: `DISPLAY PROVISIONAL — BENCH VERIFY BEFORE FREEZE`
Date: `2026-08-16`

## Requirement

MAIN owns the Raspberry Pi 4, the root of the I²C bus and one local status display. The display is informational only: loss of the display or its SPI connection must not prevent an actuator from reaching its safe OFF state.

## Selected display candidate

The physically inspected candidate is marked:

- `1.69" TFT V1.1`
- `IC: ST7789V3`
- `240(RGB)*280`
- header labels, left-to-right from the component/display side: `GND VCC SCL SDA RES DC CS BLK`
- approximately 31.5 mm wide and 48.5 mm high; final mounting-hole coordinates remain to be measured with calipers

This supersedes the earlier ILI9341/GC9A01 choice as the current MAIN candidate. It is not frozen until the exact seller/product reference and a 3.3 V bench test are recorded.

## Evidence and limits

The board marking and photographs establish controller, resolution and header order. They do **not** establish that this exact breakout accepts 5 V power or 5 V logic. CTRL/PANEL therefore uses only Raspberry Pi 3.3 V power and 3.3 V logic.

Related panel documentation found during identification:

- Team Source `TST017QVBG-01` ST7789V3 panel specification: https://www.tslcd.com/uploadfile/attachment/4c9c3ce895bcc82cf40291bec9ce1132.pdf (checked 2026-08-16). This supports a 2.8–3.3 V panel, 4-wire SPI and a 3-LED backlight, but is not proof that the photographed carrier PCB uses that exact panel.
- Attached board photographs dated 2026-08-16 are the source for the carrier marking and header order.

Unknowns remain `TBD`:

- exact seller/manufacturer and product page;
- carrier schematic and VCC input range;
- BLK input circuit, polarity and input current;
- actual total current at 3.3 V, backlight on and off;
- verified SPI clock ceiling on the assembled wiring;
- mounting-hole diameter and center coordinates.

## Signal and power path

```text
Pi 3V3 ---------------------------- TFT VCC
Pi GND ---------------------------- TFT GND
Pi SPI0 SCLK / GPIO11 ------------- TFT SCL
Pi SPI0 MOSI / GPIO10 ------------- TFT SDA
Pi GPIO25 ------------------------- TFT RES
Pi GPIO24 ------------------------- TFT DC
Pi SPI0 CE0 / GPIO8 --------------- TFT CS
Pi 3V3 -- removable link ---------- TFT BLK   (bench baseline)
```

The display is write-only in this configuration; MISO is not connected. `SCL` and `SDA` are the display board's SPI clock and serial-data labels, not the CTRL/PANEL I²C bus.

## Raspberry Pi 4 wiring contract

| TFT header | Function | Pi signal | Pi physical pin | Wiring status |
|---|---|---|---:|---|
| `GND` | logic/power return | `GND_LOGIC` | 6 | provisional |
| `VCC` | display carrier supply | `3V3` | 1 | provisional; do not use 5 V |
| `SCL` | SPI clock | `SPI0_SCLK / GPIO11` | 23 | provisional |
| `SDA` | SPI MOSI | `SPI0_MOSI / GPIO10` | 19 | provisional |
| `RES` | active-low reset | `TFT_RESET / GPIO25` | 22 | provisional |
| `DC` | data/command select | `TFT_DC / GPIO24` | 18 | provisional |
| `CS` | active-low chip select | `SPI0_CE0 / GPIO8` | 24 | provisional |
| `BLK` | backlight control/input | `3V3` through removable link | 17 | bench-only until BLK circuit is verified |

Keep the BLK link removable. Do not connect BLK directly to a GPIO until its input circuit/current has been checked. If dimming is later required, add a verified transistor/PWM stage or use the carrier's proven logic-level BLK input.

## Wiring and assembly constraints

- Use an 8-pin 2.54 mm female socket or individually labelled removable leads so the display can be replaced without desoldering the Pi interface.
- Place a local 0.1 µF ceramic capacitor between VCC and GND at the display header; add bulk capacitance only if bench measurements show supply transients.
- Keep the SPI bundle short for the first test. Record length and stable clock before freezing the harness.
- Label the two unrelated `SCL`/`SDA` pairs explicitly: `TFT_SPI_SCLK`, `TFT_SPI_MOSI`, `I2C_SCL` and `I2C_SDA`.
- The display and Pi remain on the dry side, above credible leak paths.

## Bench verification gate

1. With power disconnected, confirm no short between TFT VCC and GND.
2. Inspect header orientation from both sides and continuity-check every lead.
3. Power the display from a current-limited 3.3 V source before connecting control lines; record idle/backlight current.
4. Connect SPI/control lines and initialize as ST7789, width 240, height 280, at a conservative clock.
5. Verify solid red/green/blue/black/white screens, orientation, pixel offset and full active area.
6. Disconnect/reconnect SPI and reboot the Pi; confirm display failure does not alter actuator state.
7. Test BLK separately and record voltage, polarity and current before any GPIO/PWM connection.

After these checks, update this document, the BOM and the KiCad schematic from provisional to verified.
