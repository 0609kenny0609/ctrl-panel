# 購入部品資料インデックス

Status: `EXTRACTED / PART-TO-DOCUMENT MATCH REQUIRES PHYSICAL CHECK`
整理日: `2026-08-16`

この文書は`docs/hardware/references/`に保存された購入部品資料を、回路図・配線図・組立手順から検索できる形へ整理したものである。

PDFは資料原本、ここに記載する値は設計用の抜粋である。最終決定前には原本の該当表、現物マーキング、購入履歴を照合する。資料にない値は推定せず`TBD`とする。

## 重要な設計判断

1. **MTP4835I3は3.3Vゲート駆動でのオン抵抗が保証されていない。** データシートの保証点は`VGS=-4.5V`と`-10V`。土壌センサ用3.3Vハイサイドスイッチとしては実負荷で電圧降下・発熱を確認するか、2.5V/3.3V保証品へ変更する。
2. **WP310B-120の起動電流・拘束電流は資料にない。** `DC12V、負荷時300mA以下`だけで電源・ドライバを確定しない。実測が必要。
3. **TBD62083APGの500mA/chは絶対最大定格であり連続設計値ではない。** 8ch同時、85℃、Duty 50%のPG動作範囲は170mA/ch。実負荷、同時駆動数、周囲温度で熱計算・温度測定が必要。
4. **HC-SR04資料は2020版RCWL-9206搭載品向け。** 3.0-5.5V対応と記載されるが、所有品がこの版と一致するまで従来型HC-SR04と同様にECHOを3.3Vへ直結しない。
5. **AE-ADS1015モジュールのSDA/SCLプルアップは出荷時未接続。** バス全体のプルアップ所有者を別途決める。モジュール電源はPiと合わせて3.3Vを使用する。
6. **MCP23017のリセット時I/Oは入力。** 12Vドライバ入力は外付けプルダウンでデフォルトOFFを作る。A0-A2は浮かせない。
7. **RJ45ブレークアウト資料は機械図中心。** CTRL/PANELのI2Cピン配置を示す資料ではない。コネクタ番号と端子の導通を現物で確認してから独自バス配線を確定する。

## 資料一覧

| 分類 | 対象 | 整理後ファイル | 読取状況 | 回路図への使用 |
|---|---|---|---|---|
| SWITCH | 1MS3-T1-B1-M1-Q-Nトグル | `switch_1ms3-t1-b1-m1-q-n_toggle-drawing.pdf` | 図面を画像確認 | 条件付き可、現物端子導通を確認 |
| COMMON | 2227MC ICソケット | `common_2227mc_machine-pin-ic-socket-drawing.pdf` | 図面を画像確認 | 外形・ピッチに使用可、極数は現物確認 |
| COMMON | 2227MC重複原本 | `duplicate_common_2227mc_machine-pin-ic-socket-drawing.pdf` | SHA-256一致 | 設計には使用しない |
| ANALOG | AE-ADS1015 | `analog_ae-ads1015_module-manual_2021-02-02.pdf` | テキスト・回路図確認 | 使用可、ジャンパ状態を現物確認 |
| COMMON | AE-RJ-45-LAN-DIP-A | `common_ae-rj45-lan-dip-a_breakout-drawings.pdf` | 9ページ画像確認 | 機械図用、バス配線は別途設計 |
| COMMON | APF-10X端子台 | `common_apf-10x_terminal-block-datasheet.pdf` | 4ページ画像確認 | 候補シリーズ、現物型番確認後 |
| COMMON | APF-14X端子台 | `common_apf-14x_terminal-block-datasheet.pdf` | 4ページ画像確認 | 候補シリーズ、現物型番確認後 |
| SENSOR | HC-SR04 V-2020 | `sensor_hc-sr04-v20_manual.pdf` | 全7ページ抽出 | 所有品の版一致確認後 |
| COMMON | MCP23017/MCP23S17 | `common_mcp23017_datasheet_ds20001952d.pdf` | 全40ページ抽出 | MCP23017-E/SP一次資料として使用 |
| POWER | MJ-179PH/MJ-180PH DCジャック | `power_mj179ph-mj180ph_dc-jack-drawing.pdf` | 図面・文字確認 | MJ-179PHのピン/穴図に使用可 |
| ANALOG | MTP4835I3 Pch MOSFET | `analog_mtp4835i3_datasheet_c830i3.pdf` | 全9ページ抽出 | 3.3V駆動は実測待ち |
| POWER | Rubycon PX電解コンデンサ | `power_rubycon-px_electrolytic-capacitor-datasheet.pdf` | 全2ページ抽出 | 実購入容量/電圧照合後 |
| COMMON | RDE5C1H104J2K1H03B | `common_rde5c1h104j2k1h03b_0.1uf-capacitor-datasheet.pdf` | 全4ページ抽出 | デカップリング部品として使用可 |
| POWER | TBD62083Aシリーズ | `power_tbd62083a_datasheet_ja_2015-07-24.pdf` | 全11ページ抽出 | APG/DIPの一次資料として使用 |
| POWER | WP310B-120ポンプ | `power_wp310b-120_pump-specification_a0.pdf` | 全7ページ抽出 | 定格候補、起動/拘束/連続運転は実測待ち |
| COMMON | 5x7ユニバーサル基板 | `common_akizuki-112977_perfboard-product-note.txt` | テキスト確認 | 外形候補、現物穴数を確認 |

## 部品別抜粋

### 1MS3-T1-B1-M1-Q-N トグルスイッチ

原本: `switch_1ms3-t1-b1-m1-q-n_toggle-drawing.pdf`

- 小形トグルスイッチ、1極、3端子。
- スイッチ機能は`ON-OFF-ON`。CTRL/PANELのOFF/AUTO/ON用途と整合する。
- パネル取付・端子寸法は原本図面をKiCad外形/組立図へ転記する。
- 端子番号とレバー位置の対応は、はんだ付け前にテスターの導通モードで4個すべて確認する。
- AC定格はCTRL/PANELでは使用しない。3.3Vロジック入力専用とする。

### 2227MC 丸ピンICソケット

原本: `common_2227mc_machine-pin-ic-socket-drawing.pdf`

- 2.54mmピッチの丸ピン/マシンピンICソケットシリーズ。
- 極数と列間隔に複数バリエーションがある。
- MCP23017用28P 300mil、TBD62083APG用18P 300milが購入品と一致するか現物で確認する。
- PDFの2ファイルはSHA-256が一致する完全重複。重複側は削除せず`duplicate_`付きで保管した。

### AE-ADS1015 12bit ADCモジュール

原本: `analog_ae-ads1015_module-manual_2021-02-02.pdf`

- IC: ADS1015、12bit、最大3.3kSPS、PGA内蔵。
- モジュール電源: 2-5V。CTRL/PANELでは3.3Vで使用する。
- 入力: A0-A3、シングルエンド4chまたは差動2ch。
- I2Cアドレス: `0x48`-`0x4B`。出荷時ADRはプルダウンされ`0x48`。
- 2台目を`0x49`にする方法はADR配線/はんだ設定と実バススキャンで確認する。
- SDA/SCLの10kΩプルアップは基板裏ジャンパで接続可能だが、出荷時は未接続。
- ALTはプルアップ済み。
- モジュール部品: 10kΩ抵抗x4、0.1uF x2、フェライトビーズx2。
- ADS1015のPGAフルスケール設定を上げても、アナログ入力端子を電源レール以上へ印加できるわけではない。センサ出力は3.3V範囲内に収める。

### AE-RJ-45-LAN-DIP-A ブレークアウト

原本: `common_ae-rj45-lan-dip-a_breakout-drawings.pdf`

- 9ページの基板穴加工図・寸法図・関連コネクタ図面。
- 基板外形図の代表寸法は約25.36mm x 15.0mm。最終値は原本図面と現物を照合する。
- 資料はEthernet信号割当をCTRL/PANELへ流用する根拠ではない。
- 独自I2C BUSのピン番号は現物のプラグ接点からDIP端子まで導通確認し、BUS IN/OUT双方で記録する。
- 完成後は`CTRL/PANEL I2C BUS - NOT ETHERNET`表示を必須とする。

### APF-10X / APF-14X 端子台

原本:

- `common_apf-10x_terminal-block-datasheet.pdf`
- `common_apf-14x_terminal-block-datasheet.pdf`

共通:

- Phoenix Contact系のプリント基板用端子台資料。
- 端子ピッチ5.08mm。
- 極数違いのシリーズ資料であり、PDF名だけでは購入した2P/3Pの末尾型式を確定できない。
- 定格、線径、ねじ締付トルク、基板穴径は正確な現物型式を確認してから配線図へ固定する。
- 12V負荷端子はAC定格ではなく、実負荷電流、線材、温度、ねじ保持を基準に評価する。

### HC-SR04 V-2020 超音波測距モジュール

原本: `sensor_hc-sr04-v20_manual.pdf`

- 対象版: RCWL-9206搭載の2020版。
- 電源: 3.0-5.5V。
- 動作電流: 2.2mA typ、3mA max。
- 距離: 2-450cm代表、平面対象で最大値記載あり。
- 測定周期: 200ms。
- 温度: -10-70℃（アルミ探頭）、プラスチック探頭は上限60℃。
- GPIO/UART/I2Cの3モード。初期状態は従来互換GPIO。
- GPIO: 10usを超えるTRIGパルス、ECHOパルス幅から距離算出。
- I2C設定時アドレス: `0x57`、測定命令`0x01`、200ms以上待って3byteを読む。
- 所有品の基板裏面にRCWL-9206およびR4/R5設定が確認できない限り、この3.3V対応を採用しない。
- タンク上では結露、反射面、最小距離、ケーブル引回しを実環境で確認する。

### MCP23017-E/SP 16bit I2C GPIOエキスパンダ

原本: `common_mcp23017_datasheet_ds20001952d.pdf`

- 資料番号: Microchip `DS20001952D`、2022年版。
- 電源: 1.8-5.5V。CTRL/PANELでは3.3V。
- I2C: 100kHz、400kHz、1.7MHz対応。ケーブルバス初期試験は100kHzから開始する。
- A0-A2により最大8アドレス。未使用アドレス端子を浮かせない。
- 28-pin SPDIPの主要ピン:
  - 1-8: GPB0-GPB7
  - 9: VDD
  - 10: VSS
  - 11,14: NC
  - 12: SCL
  - 13: SDA
  - 15-17: A0-A2
  - 18: RESET
  - 19: INTB
  - 20: INTA
  - 21-28: GPA0-GPA7
- リセット/電源投入時、I/O方向は入力。アクチュエータOFFを保証する外付けプルダウンが必要。
- GPIO内部プルアップは代表75uA、保証範囲40-115uA（5V条件）。スイッチ回路は抵抗値・ノイズ余裕を別途評価する。
- 絶対最大の単ピンソース/シンク25mAは通常動作目標ではない。LEDやドライバ入力を含めDC特性に基づいて設計する。
- 使用資料の先頭注記ではMCP23017のGPA7/GPB7に制約が記載されているため、初版ではこの2ピンを安全入力用途へ割り当てず、データシート版と実物シリコンを再確認する。

### MJ-179PH DCジャック

原本: `power_mj179ph-mj180ph_dc-jack-drawing.pdf`

- MJ-179PHセンターピン径: 1.95 +/- 0.05mm。MJ-180PHは2.35 +/- 0.05mm。
- 購入候補MJ-179PHは2.1mmプラグ系として現物嵌合を確認する。
- 定格: DC12V 4A、スイッチ接点側DC12V 2A。
- 接触抵抗: 30mΩ max。
- 端子: センター`J`、ばね`S`、固定`B`。プラグ未挿入/挿入時のS-B接点を導通確認する。
- CTRL/PANELではセンタープラスを採用予定。回路図・筐体ラベル・電源実物を一致させる。

### MTP4835I3 P-channel MOSFET

原本: `analog_mtp4835i3_datasheet_c830i3.pdf`

- Pch enhancement MOSFET、`VDS=-30V`。
- パッケージTO-251AB/TO-251S。ピン1=Gate、2=Drain、3=Source。
- `VGS(th)=-1.0`から`-2.5V`は導通開始条件であり、低オン抵抗保証ではない。
- RDS(on):
  - 17mΩ typ / 25mΩ max @ VGS=-10V, ID=-10A
  - 26mΩ typ / 35mΩ max @ VGS=-4.5V, ID=-6A
- 3.3V駆動の保証値はない。土壌センサ合計電流でスイッチ出力電圧、MOSFET温度、OFF時漏れを実測する。
- Sourceを3.3V側、Drainをセンサ電源側、GateをプルアップしてデフォルトOFFとする候補。現物の正面方向とピン順を組立前に再確認する。

### Rubycon PX 電解コンデンサ

原本: `power_rubycon-px_electrolytic-capacitor-datasheet.pdf`

- 105℃標準シリーズ、静電容量許容差+/-20%。
- BOM候補`470uF 25V`の場合、表の代表サイズは8 x 11.5mm、定格リプル440mArms（105℃、120Hz）。
- 実購入品の外装に`470uF 25V`と極性帯があることを確認する。
- 12Vレールで定格電圧余裕はあるが、逆極性、ポンプ逆起電力、リプル、実温度を確認する。

### RDE5C1H104J2K1H03B セラミックコンデンサ

原本: `common_rde5c1h104j2k1h03b_0.1uf-capacitor-datasheet.pdf`

- 容量: 0.10uF +/-5%。
- 定格: 50Vdc。
- 温度特性: C0G、-55から125℃。
- リード間隔: 5.0 +/-0.8mm、線径0.5 +/-0.05mm。
- 外形: L 5.5mm以下、W 4.0mm以下、T 3.15mm以下。
- MCP23017など各ICのVDD-VSS直近に配置するデカップリング候補。

### TBD62083APG 8ch DMOSシンクドライバ

原本: `power_tbd62083a_datasheet_ja_2015-07-24.pdf`

- CTRL/PANEL対象: `TBD62083APG`、P-DIP18、300mil、2.54mm。
- 8chローサイド・シンク、誘導性負荷用クランプダイオード内蔵。
- ピン:
  - 1-8: I1-I8
  - 9: GND
  - 10: COMMON
  - 11-18: O8-O1
- 絶対最大: VOUT 50V、IOUT 500mA/ch、PG許容損失1.47W @25℃。
- 出力ON入力条件: 2.5V min。3.3Vロジックで条件を満たすが、GPIO/MCP23017のHigh電圧も含めて確認する。
- 代表ON電圧:
  - 0.2V typ / 0.325V max @100mA
  - 0.4V typ / 0.65V max @200mA
  - 0.7V typ / 1.14V max @350mA
- PG、8ch、Ta=85℃、Duty 50%、Tj=120℃条件の動作範囲は170mA/ch。
- COMMONは誘導性負荷のプラス電源側へ接続するクランプ経路。GNDと取り違えない。
- 過電流・過電圧保護は内蔵されない。ヒューズ/保護、配線ショート、パッケージ発熱を別途設計する。

### WP310B-120 DCポンプ

原本: `power_wp310b-120_pump-specification_a0.pdf`

- メーカー: MERCURY INDUSTRY CO LIMITED。
- 資料版: A/0、2022-09-16。
- 表紙は`W310B-120`、本文は`WP310B-120`と表記揺れがある。現物ラベルを正とする。
- 定格: DC12V。
- 使用電圧: DC11.2-12.8V。
- 水負荷時電流: 300mA以下と記載。
- 流量: 800mL/min以上と記載されるが、配管/揚程条件が曖昧なためシステム流量として保証しない。
- 最大負圧: -25kPa以上の記載。
- 使用温度: 5-45℃、30-80%RH。
- 寿命試験: 水運転、1秒ON/1秒OFF、50,000回。
- 出口閉塞DC12V連続2分で燃焼・発煙なしという異常試験記載は、連続閉塞運転の許可ではない。
- モータ端子は380℃、3秒以内のはんだ付け条件。
- 起動電流、拘束電流、連続ON許容時間、極性、逆起電力、吸込/吐出口径は資料で確定できない。すべて現物測定・確認が必要。

### 5 x 7cm 両面スルーホール基板

原本: `common_akizuki-112977_perfboard-product-note.txt`

- 秋月販売コード: 112977。
- メーカー: Shenzhen DJX Elec&Tech Co.,Ltd。
- 外形: 70 x 50mm、厚さ1.6mm。
- ランドピッチ: 2.54 x 2.54mm。
- 両面、はんだメッキ、スルーホール。
- 取付穴径: 2.2mm。
- 取付穴中心間: 66 x 46mm。
- 穴数、端部余白、実際の銅ランド品質は到着品を数えて組立図へ反映する。

## 資料が未登録の購入/所有候補

今回のフォルダには、少なくとも以下の確定資料がまだない。

- 1.69インチST7789V3表示キャリア基板そのもののデータシート/販売ページ。
- M120200-A010JP 12V/2A電源の出力仕様・極性資料。
- 12V 30mmファンとSan Cooler 92の正確な購入型番別資料。
- 1N5819、抵抗、ピンヘッダなど一般部品の購入品仕様。
- 土壌水分センサ実物の正確な版・出力仕様。

不足資料が追加されたら、このインデックスへ追記し、`docs/hardware/bom.md`のTBD/確認表と同期する。

## 原本名の変更記録

| 元ファイル名 | 整理後 |
|---|---|
| `1MS3T1B1M1QNS.pdf` | `switch_1ms3-t1-b1-m1-q-n_toggle-drawing.pdf` |
| `2227MC-XX-XX.pdf` | `common_2227mc_machine-pin-ic-socket-drawing.pdf` |
| `2227MC-XX-XX (1).pdf` | `duplicate_common_2227mc_machine-pin-ic-socket-drawing.pdf` |
| `AE-ADS1015_20210202.pdf` | `analog_ae-ads1015_module-manual_2021-02-02.pdf` |
| `AE-RJ-45-LAN-DIP-A.pdf` | `common_ae-rj45-lan-dip-a_breakout-drawings.pdf` |
| `APF-10X.pdf` | `common_apf-10x_terminal-block-datasheet.pdf` |
| `APF-14X.pdf` | `common_apf-14x_terminal-block-datasheet.pdf` |
| `hc-sr04_v20.pdf` | `sensor_hc-sr04-v20_manual.pdf` |
| `j_px.pdf` | `power_rubycon-px_electrolytic-capacitor-datasheet.pdf` |
| `MCP23017-Data-Sheet-DS20001952.pdf` | `common_mcp23017_datasheet_ds20001952d.pdf` |
| `mj179ph_mj180ph.pdf` | `power_mj179ph-mj180ph_dc-jack-drawing.pdf` |
| `mtp4835i3.pdf` | `analog_mtp4835i3_datasheet_c830i3.pdf` |
| `RDE5C1H104J2K1H03B.pdf` | `common_rde5c1h104j2k1h03b_0.1uf-capacitor-datasheet.pdf` |
| `TBD62083AFG_datasheet_ja_20150724.pdf` | `power_tbd62083a_datasheet_ja_2015-07-24.pdf` |
| `WP310B_120.pdf` | `power_wp310b-120_pump-specification_a0.pdf` |
| `[112977]両面スルーホールユニバーサル基板 57.txt` | `common_akizuki-112977_perfboard-product-note.txt` |

