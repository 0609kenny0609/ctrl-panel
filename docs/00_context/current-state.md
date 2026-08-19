# Current State
Status: `HARDWARE ORDERED / PI BRING-UP COMPLETE`
Date: `2026-08-16`

## Frozen enough to proceed
- CTRL/PANEL / ctrl-panel
- Pi 4 central controller/server
- I²C-centric module architecture
- 12V actuator power separate from I²C and Pi power
- enclosed smart plug for AC100V light
- MCP23017 for digital expansion
- three MCP23017 devices: SWITCH `0x20`, ANALOG/SENSOR `0x21`, POWER/PUMP `0x22` candidate assignments
- two AE-ADS1015 modules at candidate addresses `0x48` and `0x49`
- four ON-OFF-ON toggles in a 2×4 matrix plus three direct event keys
- measurement-only switched 3.3V soil-sensor rail using a local MCP23017 output and P-channel MOSFET
- TBD62083APG-class driver for 12V loads
- exposed perfboard LAB prototype
- initial electronic-component order placed; inspect markings, dimensions and quantities on arrival

## Tentative
- RJ45 mechanical implementation and pinout
- I²C pull-ups
- shared suction manifold
- MAIN ST7789V3 1.69-inch 240×280 SPI display candidate; photographed header order is known, but carrier VCC range and BLK circuit remain to be bench-verified
- long-term DHT11/tank-HC-SR04 endpoint: direct Pi GPIO for bench versus local Pico-class acquisition
- TM1637 maintenance-display adoption
- mobile framework
- smart-plug software integration path

## Unresolved decisions
- 実機バススキャンによるMCP23017・ADS1015候補アドレスの確定
- BUS IN/BUS OUTのRJ45ピン配置、誤挿入対策、最大配線長
- プルアップ抵抗値、配置、バス全体での個数
- 12V負荷の実測起動電流に基づく電源容量と同時駆動制限
- ポンプ配管の継手、チューブ材・内径、逆流・漏水対策
- センサ異常、通信断、再起動時にAUTO制御を再開する条件
- ローカルAPI/UIの認証・ネットワーク境界
- ST7789V3表示モジュールの購入元/正確な型番、3.3V実機動作、消費電流、BLK端子特性と取付穴寸法の確定

## Consistency findings
- 基準文書間で、Pi 4、I²C、電源分離、MCP23017、外付け12Vドライバ、市販スマートプラグの方針は一致している。
- `roadmap.md` のv0.1はポンプとスマートプラグを含む一方、この文書のImmediate milestoneはファン中心である。安全性と部品検証を優先し、最初の統合縦切りはファンとし、ポンプ・スマートプラグは独立検証後にv0.1へ追加する。
- 「むき出しLABデザイン」と水回りの近接は、そのままでは安全要求と両立しない。むき出し基板は乾燥側かつ漏水経路より上に限定し、POWER/PUMPの端子・配線とポンプ接続部は接触・飛沫・滴下への保護を要する。

## Verify electrically
- TBD62083 package dissipation under simultaneous loads
- WP310B-120 startup current
- fan startup current
- clamp path
- HC-SR04 voltage interface
- I²C behavior over selected cable length/topology
- ADC range vs sensor outputs
- default safe state during Pi/I²C reset

## Immediate milestone
One vertical slice: Pi boot → one sensor → one physical switch → one 12V fan through I/O expander+driver → log → local API/UI.

Raspberry Pi 4 bring-up is complete: OS/SSH, Wi-Fi-only reboot, repository checkout,
Python environment, I²C/SPI and boot diagnostics were verified. The next workstream is
software mock/HAL preparation while parts are in transit. Do not connect pumps or 12V
loads until their individual bench-verification gates are ready.

### v0.1 integration gates
1. 部品到着前: モックHAL、状態モデル、ログ、API、AUTO/MANUAL/OFFの状態遷移を定義する。
2. ベンチ: MCP23017入力1点、ADC入力1点、TBD62083APG出力1点と12Vファンを個別確認する。
3. 安全確認後: 上記を統合し、起動・停止・I²C断でファンがOFFになることを確認する。
4. ポンプ: 起動/定常電流、クランプ、温度、最大ON時間、空運転・漏水対策の確認後に追加する。
5. スマートプラグ: ローカル制御方式と通信断時挙動を確認後に追加する。DIY基板へAC100Vを引き込まない。
