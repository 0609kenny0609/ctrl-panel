# Raspberry Pi 4 初期セットアップ

状態: `初期セットアップ完了 / 周辺機器未接続`

対象: [GitHub Issue #2](https://github.com/0609kenny0609/ctrl-panel/issues/2)

## 安全条件

初期セットアップ中はポンプ、ファン、12V電源、モジュール配線、水回りをすべて
外す。Pi本体、適切なUSB-C電源、microSDカード、ネットワーク接続だけで実施する。
パスワード、Wi-Fi認証情報、SSH秘密鍵、GitHub token、秘密を含む出力はcommitしない。

## SDカードを交換した場合

Pi 4本体には通常のOS環境は保存されない。OS、user、SSH設定とhost key、package、
Git checkout、Python環境、I2C設定、service、logは通常boot storage上にある。

- 別の空SDまたは新規imageを書いたSDでは、OSとproject setupをやり直す。
- 元のsetup済みSDを戻せば、通常はそのSDの環境に戻る。
- 元SDのcloneで移行できるが、同じhostnameとSSH host keyの複製を同一networkで
  同時稼働させない。
- Pi本体側のbootloader EEPROMは残るが、OS setupの代わりにはならない。

見つかったSDを上書きする前に、別PCでmountまたはimage化し、以前の設定や回収すべき
dataがないか確認する。

## 初期値

実機未確認値は `TBD` のままとする。

| 項目 | 初期値 |
|---|---|
| 機種 | Raspberry Pi 4 |
| OS | Debian GNU/Linux 13 (trixie)、64-bit desktop image |
| hostname | `ctrlpanel` |
| 管理user | `itk` |
| locale / timezone | 必要な日本語locale / `Asia/Tokyo` |
| remote access | SSH、公開鍵認証を推奨 |
| repository | `https://github.com/0609kenny0609/ctrl-panel.git` |
| checkout先 | `/home/itk/ctrl-panel` |
| Python | repository直下の非追跡 `.venv` |
| I2C | `/dev/i2c-1` 確認済み |
| 常駐方針 | systemd。安全契約確定までactuatorはOFF |

OS release名は固定しない。公式Imagerの現行64-bit Liteを選び、実際のversionを記録する。

## 1. SDカードへOSを書き込む

信頼できるPCでRaspberry Pi Imagerを使う。

1. Raspberry Pi 4と現行Raspberry Pi OS Lite (64-bit)を選ぶ。
2. 書き込み先microSDを慎重に選ぶ。既存内容は消去される。
3. OS customizationでhostname、管理user、timezone、keyboard、Wi-Fi countryを設定する。
4. SSHを有効化する。公開鍵認証を優先し、鍵がない場合だけ一時的にpassword認証を使う。
5. 書き込みとverifyを終え、電源OFFのPiへ挿入する。可能ならEthernetで初回起動する。

Imagerへ入力したpasswordとWi-Fi情報はrepository外で管理する。

公式資料:

- [Getting started](https://www.raspberrypi.com/documentation/computers/getting-started.html)
- [Configuration](https://www.raspberrypi.com/documentation/computers/configuration.html)
- [Remote access](https://www.raspberrypi.com/documentation/computers/remote-access.html)

## 2. 初回SSH接続

Windows PowerShellから接続する。`<user>` は作成したuserへ置き換える。

```powershell
ssh <user>@ctrl-panel-pi.local
```

初回は表示されたhost key fingerprintを手元で照合してから受け入れる。新規OS imageでは
host keyも変わるため、古い `known_hosts` entryで警告されることがある。SDを交換した
事実を確認してから、該当hostだけを削除する。

```powershell
ssh-keygen -R ctrl-panel-pi.local
```

Pi上で機体情報と時刻状態を確認する。

```bash
hostnamectl
cat /etc/os-release
uname -a
timedatectl status
systemctl is-enabled ssh
systemctl is-active ssh
```

## 3. 更新、repository取得、bootstrap

```bash
sudo apt update
sudo apt full-upgrade
sudo reboot
```

再接続後:

```bash
sudo apt install --yes git ca-certificates
git clone https://github.com/0609kenny0609/ctrl-panel.git ~/ctrl-panel
cd ~/ctrl-panel
bash scripts/pi/bootstrap.sh
sudo reboot
```

非公開repositoryではSSH鍵またはcredential helperを使う。clone URL、shell history、script、
tracked fileへtokenを入れない。

`bootstrap.sh` は診断toolを導入し、`raspi-config` 経由でSSH/I2Cを有効化し、`.venv` と
起動時診断serviceを作る。SPIもMAIN表示器の試験に備えて有効化する。actuatorの設定や
通電は行わない。日常の接続、IP探索、host key更新、復旧は
[`../operations/pi4-access.md`](../operations/pi4-access.md)を参照する。

## 4. 再起動後の確認

```bash
cd ~/ctrl-panel
bash scripts/pi/diagnose.sh
systemctl status ctrl-panel-boot-check.service --no-pager
journalctl -u ctrl-panel-boot-check.service -b --no-pager
```

期待する初期状態:

- SSH、時刻同期、`ctrl-panel-boot-check.service` がactive/successful。
- `/dev/i2c-1` が存在し、`i2c_dev` moduleがload済み。
- I2C機器未接続なら `i2cdetect -y 1` がすべて `--` でも正常。
- 後で接続する候補addressはMCP23017 `0x20`–`0x22`、ADS1015 `0x48`–`0x49`。
  addressが見えても、それだけでdevice同定完了とはしない。

通電中に配線を変えながらscanしない。一度電源を切り、busを3.3V logicに保つ。
projectのRJ45 I2C cableをEthernet機器へ接続しない。

## 5. 運用方針

- 永続serviceはsystemdを使い、login shellのstartup fileへ置かない。
- application確定後は専用の非root userで動かす。I2C accessだけを理由にroot実行しない。
- 起動中、およびHALの安全初期化完了まではactuatorをOFFに保つ。
- 初期はjournaldを使う。application log保持・rotationはdata量確定まで `TBD`。
- OS security updateは計画的に適用し、空き容量を確認する。必要時はrebootし、運用へ戻す
  前にboot checkを再実施する。
- 設定、application data、再作成できない校正値をbackupする。`.venv` は対象外。
  保存先とrestore drillは `TBD`。

## 実施記録

実機で埋めてIssue #2を更新する。秘密情報は貼らない。

| 確認項目 | 結果 |
|---|---|
| 実施日 / 実施者 | 2026-08-16 / Codex（user立会い） |
| Pi型式 / RAM | Raspberry Pi 4 Model B Rev 1.5 / 4 GB |
| OS (`PRETTY_NAME`) | Debian GNU/Linux 13 (trixie) |
| kernel / architecture | `6.18.39+rpt-rpi-v8` / `aarch64` |
| hostname / 管理user | `ctrlpanel` / `itk` |
| network経路 / SSH公開鍵認証 | Wi-Fi `wlan0` / 成功（固定IP化は未実施） |
| 時刻同期 / timezone | NTP同期済み / `Asia/Tokyo` |
| repository commit | `2820b23`（branch `agent/document-hardware-baseline`） |
| Python version / `.venv` | Python 3.13.5 / 作成済み |
| `/dev/i2c-1` | 存在、`i2c_dev` load済み |
| `i2cdetect -y 1` 要約 | 全address `--`（機器未接続のため正常） |
| SPI | `/dev/spidev0.0`、`/dev/spidev0.1` 存在 |
| reboot後boot-check service | enabled / active / successful |
| backup / restore確認 | `TBD` |
| 例外 / follow-up | Pi側の `scripts/pi/` はローカル未commit版を一時同期。固定IPまたはDHCP予約、backup/restore、周辺機器接続試験は別途実施 |
