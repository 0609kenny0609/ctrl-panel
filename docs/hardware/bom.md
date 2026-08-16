# BOM — v0.1/v1 Candidate
Status: `INITIAL ORDER PLACED, VERIFY ON ARRIVAL`

購入部品PDFから抽出した仕様、設計上の注意、原本名対応は[`references/parts-index.md`](references/parts-index.md)を参照する。

| Category | Part | Qty target | Reference | Status |
|---|---|---:|---|---|
| 12V supply | M120200-A010JP 12V2A | 1 | 秋月 130364 https://akizukidenshi.com/catalog/g/g130364/ | Baseline |
| Pump | WP310B-120 | 1 purchased | 秋月 131828 https://akizukidenshi.com/catalog/g/g131828/ | Baseline candidate |
| Small fan | 12V 30×30×10mm | 3 purchased | 秋月 102439 https://akizukidenshi.com/catalog/g/g102439/ | Test |
| Large fan | San Cooler 92 12V | 3 purchased | 秋月 131310 https://akizukidenshi.com/catalog/g/g131310/ | Test |
| Digital I/O | MCP23017-E/SP | 3 | 秋月 109486 https://akizukidenshi.com/catalog/g/g109486/ | SWITCH, ANALOG/SENSOR, POWER/PUMP ×1 each |
| MCP23017 socket | 28P 300mil round-pin IC socket | 3 | 秋月 101339 https://akizukidenshi.com/catalog/g/g101339/ | One per MCP23017 |
| Load driver | TBD62083APG | 2 | 秋月 110669 | Baseline candidate |
| Analog ADC | AE-ADS1015, 12-bit 4ch I²C module | 2 | 秋月 113838 https://akizukidenshi.com/catalog/g/g113838/ | Selected candidate; verify 0x48/0x49 and 3.3V input |
| Soil power switch | MTP4835I3 Pch MOSFET | 1 used, 3 purchased | 秋月 116096 https://akizukidenshi.com/catalog/g/g116096/ | Candidate; verify at VGS≈−3.3V |
| Mode toggle | 1MS3-T1-B1-M1-Q-N, ON-OFF-ON center-off SPDT | 4 purchased / 4 used | 秋月 112712 https://akizukidenshi.com/catalog/g/g112712/ | Selected for 2×4 matrix; no spare in initial order |
| Event key | salvaged keyboard/tact key | 3 | owned | Unassigned direct inputs |
| Diode stock | 1N5819 | 1 pack | 秋月 117244 https://akizukidenshi.com/catalog/g/g117244/ | General stock |
| 12V jack | MJ-179PH 2.1mm | 1 | 秋月 106568 https://akizukidenshi.com/catalog/g/g106568/ | Baseline |
| Screw terminal | 2P terminal block | 10 purchased | 秋月 108369 https://akizukidenshi.com/catalog/g/g108369/ | Baseline |
| Sensor terminal | 3P terminal block | 5 purchased | 秋月 108368 | Initial order |
| Perfboard | double-sided through-hole universal board 5×7 | 5 purchased | 秋月 112977 | Verify actual hole grid on arrival |
| Pin header | 1×40, 2.54mm | 1 purchased | 秋月 100167 | Initial order |
| MAIN display | 1.69-inch TFT V1.1, ST7789V3, 240×280, 8-pin SPI breakout | 1 owned | exact seller/product TBD; physical photos + `docs/hardware/main-module.md` | Candidate; 3.3V-only bench wiring, verify VCC/BLK/current |
| Smart plug | TP-Link Tapo P110M | 1 | external retail | Baseline candidate |
| Tubing | soft tube around ID 6mm | TBD | external | Verify fit |
| RJ45/CAT | LAN connector DIP kit; final panel/keystone connectors and short CAT cabling | 7 DIP kits purchased; final panel parts TBD | 秋月 105404 / external | Six ports for four-box daisy-chain plus one spare; NOT Ethernet |
| Tank/operator ranging | HC-SR04 | 2 total: one owned and one added | 秋月 111009 / owned | Tank level and operator-zone object detection; confirm added order on arrival |
| Bulk capacitor | 470µF 25V electrolytic | 2 recommended, purchase status TBD | 秋月 117883 or equivalent | 12V rail stabilization; polarity-sensitive |
| Pull/default resistor | 10kΩ 1/4W | at least 10 from owned stock or purchase | owned / 秋月 108550 | Confirm stock before assembly |

## TBD / verification register

| Priority | Item | Evidence needed before freeze |
|---|---|---|
| P0 | WP310B-120 | メーカー資料または実測による定常/起動/拘束電流、定格連続時間、極性、流量・揚程条件 |
| P0 | TBD62083APG | メーカーデータシートによる3.3V入力適合、各ch電流、パッケージ損失、クランプ端子の接続条件。実負荷での温度測定 |
| P0 | 12V電源 | 同時起動の最悪電流、余裕率、DCジャック・端子・配線の定格との整合 |
| P0 | ファン2種 | 定常/起動電流、極性、内蔵保護、TBD62083との組合せ温度 |
| P0 | デフォルトOFF部品 | MCP23017リセット中にドライバ入力をLOWへ保持する抵抗値と配置 |
| P1 | AE-ADS1015 ×2 | 3.3V供給、入力許容範囲、0x48/0x49設定、プルアップ非重複、Linux/Python動作 |
| P1 | MTP4835I3 soil power | VGS≈−3.3Vでの合計負荷電流、出力電圧、発熱、Hi-Z/reset時OFF |
| P1 | 土壌水分センサ | 使用電圧時の出力範囲、ADC絶対最大定格との整合、実培地での乾湿校正 |
| P1 | HC-SR04 | ECHOの実電圧と3.3Vへのレベル変換、湿気・結露を含む設置条件 |
| P1 | MAIN ST7789V3 display | 購入元/正確な型番、キャリア基板のVCC範囲、3.3V時の総電流、BLK極性/入力電流、安定SPIクロック、取付穴寸法 |
| P1 | RJ45/CAT | ピン配置、対の使い方、ケーブル長、総容量、プルアップ、コネクタ表示と誤接続対策 |
| P1 | 配管 | WP310B-120口径の現物確認、チューブ適合、抜け止め、逆流、呼び水、漏れ試験 |
| P2 | Tapo P110M | 採用地域/ファームウェアで利用できるローカル連携方式、通信断・再起動時挙動 |

`Baseline candidate` は採用確定を意味しない。部品固有の電気値はメーカー資料の参照先と確認日を記録してから凍結する。

Owned: Pi4, Pi Zero, Pico, camera, HC-SR04, DHT11, Capacitive Soil Moisture V2.0, PN2222A×2, 74HC595×2, L293D×2, pots, LEDs, resistors, capacitors, buzzer, contact sensor, servo, stepper, Arduino-kit parts.
