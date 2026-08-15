# BOM — v0.1/v1 Candidate
Status: `PURCHASE-BASELINE, VERIFY BEFORE FINAL`

| Category | Part | Qty target | Reference | Status |
|---|---|---:|---|---|
| 12V supply | M120200-A010JP 12V2A | 1 | 秋月 130364 https://akizukidenshi.com/catalog/g/g130364/ | Baseline |
| Pump | WP310B-120 | 1 initially, up to 3–4 | 秋月 131828 https://akizukidenshi.com/catalog/g/g131828/ | Baseline candidate |
| Small fan | 12V 30×30×10mm | 1 test, possibly 3 | 秋月 102439 https://akizukidenshi.com/catalog/g/g102439/ | Test |
| Large fan | San Cooler 92 12V | 1 test, possibly 3 | 秋月 131310 https://akizukidenshi.com/catalog/g/g131310/ | Test |
| Digital I/O | MCP23017-E/SP | 2 | 秋月 109486 https://akizukidenshi.com/catalog/g/g109486/ | Baseline |
| Load driver | TBD62083APG | 2 | 秋月 110669 | Baseline candidate |
| Analog ADC | I²C ADC, MCP3424-class candidate | 1–2 | verify exact product | TBD |
| Diode stock | 1N5819 | 1 pack | 秋月 117244 https://akizukidenshi.com/catalog/g/g117244/ | General stock |
| 12V jack | MJ-179PH 2.1mm | 1 | 秋月 106568 https://akizukidenshi.com/catalog/g/g106568/ | Baseline |
| Screw terminal | 2P terminal block | 5–10 | 秋月 108369 https://akizukidenshi.com/catalog/g/g108369/ | Baseline |
| Smart plug | TP-Link Tapo P110M | 1 | external retail | Baseline candidate |
| Tubing | soft tube around ID 6mm | TBD | external | Verify fit |
| RJ45/CAT | short bus cabling | TBD | external | Mechanical TBD |

## TBD / verification register

| Priority | Item | Evidence needed before freeze |
|---|---|---|
| P0 | WP310B-120 | メーカー資料または実測による定常/起動/拘束電流、定格連続時間、極性、流量・揚程条件 |
| P0 | TBD62083APG | メーカーデータシートによる3.3V入力適合、各ch電流、パッケージ損失、クランプ端子の接続条件。実負荷での温度測定 |
| P0 | 12V電源 | 同時起動の最悪電流、余裕率、DCジャック・端子・配線の定格との整合 |
| P0 | ファン2種 | 定常/起動電流、極性、内蔵保護、TBD62083との組合せ温度 |
| P0 | デフォルトOFF部品 | MCP23017リセット中にドライバ入力をLOWへ保持する抵抗値と配置 |
| P1 | I²C ADC | 型番、供給電圧、入力許容範囲、チャネル数、速度、アドレス、Linux/Python対応 |
| P1 | 土壌水分センサ | 使用電圧時の出力範囲、ADC絶対最大定格との整合、実培地での乾湿校正 |
| P1 | HC-SR04 | ECHOの実電圧と3.3Vへのレベル変換、湿気・結露を含む設置条件 |
| P1 | RJ45/CAT | ピン配置、対の使い方、ケーブル長、総容量、プルアップ、コネクタ表示と誤接続対策 |
| P1 | 配管 | WP310B-120口径の現物確認、チューブ適合、抜け止め、逆流、呼び水、漏れ試験 |
| P2 | Tapo P110M | 採用地域/ファームウェアで利用できるローカル連携方式、通信断・再起動時挙動 |

`Baseline candidate` は採用確定を意味しない。部品固有の電気値はメーカー資料の参照先と確認日を記録してから凍結する。

Owned: Pi4, Pi Zero, Pico, camera, HC-SR04, DHT11, Capacitive Soil Moisture V2.0, PN2222A×2, 74HC595×2, L293D×2, pots, LEDs, resistors, capacitors, buzzer, contact sensor, servo, stepper, Arduino-kit parts.
