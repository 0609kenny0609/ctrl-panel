# Raspberry Pi 4 接続・復旧runbook

状態: `実機確認済み`  
最終確認: `2026-08-16`

## 管理対象

| 項目 | 値 |
|---|---|
| hostname | `ctrlpanel` |
| 管理user | `itk` |
| 接続方式 | Wi-Fi上のSSH公開鍵認証 |
| repository | `/home/itk/ctrl-panel` |
| Windows側秘密鍵 | `C:\Users\<windows-user>\.ssh\ctrl_panel_pi` |
| machine-local設定 | repository直下の`.local/pi4-setup.txt`（Git対象外） |

パスワード、Wi-Fi認証情報、秘密鍵をこの文書、Issue、commit、shell出力へ貼らない。
`.local/pi4-setup.txt`の項目は[`../../config/pi4-setup.example.txt`](../../config/pi4-setup.example.txt)
を雛形にする。

## 通常接続

まずmDNS名を試す。

```powershell
ssh -i $env:USERPROFILE\.ssh\ctrl_panel_pi itk@ctrlpanel.local
```

Windows環境でmDNSが解決しない場合は、ルーターのDHCPクライアント一覧から`ctrlpanel`を
探すか、既知のIPへpingしてから接続する。IPアドレスは変動し得るため文書へ固定値を
記録しない。

```powershell
ping <pi-ip-address>
ssh -i $env:USERPROFILE\.ssh\ctrl_panel_pi itk@<pi-ip-address>
```

安定運用では、Pi側へ固定IPを直書きするよりルーターで`ctrlpanel`のDHCP予約を行う。

## 接続直後の確認

```bash
hostname
ip -4 -brief addr show wlan0
timedatectl status
cd ~/ctrl-panel
bash scripts/pi/diagnose.sh
systemctl status ctrl-panel-boot-check.service --no-pager
```

通常状態はSSH active、NTP同期済み、`/dev/i2c-1`と`/dev/spidev0.0`/`0.1`が存在、
`vcgencmd get_throttled`が`0x0`である。I2C機器未接続時の全`--`は正常。

## 再起動と復帰確認

```bash
sudo reboot
```

SSH切断後、1～3分待って通常接続を再試行する。更新直後は初回起動が長くなる場合がある。
復帰後は診断と失敗serviceを確認する。

```bash
cd ~/ctrl-panel
bash scripts/pi/diagnose.sh
systemctl --failed
journalctl -u ctrl-panel-boot-check.service -b --no-pager
```

## よくある復旧

### IPが分からない

1. `ctrlpanel.local`を試す。
2. ルーターの管理画面でhostname `ctrlpanel`を探す。
3. 見つからなければ一時的にLANを接続し、ルーター上の有線IPからSSHする。
4. 接続後に`nmcli device status`と`nmcli connection show --active`でWi-Fiを確認する。

### host key警告

SD再書込みなど、host keyが変わった理由を確認してから該当entryだけを削除する。

```powershell
ssh-keygen -R ctrlpanel.local
ssh-keygen -R <pi-ip-address>
```

理由が確認できない警告を無視して接続しない。

### 公開鍵で接続できない

一時LANまたは物理consoleでPiへ入り、`~/.ssh/authorized_keys`、所有者、permissionを確認する。

```bash
chmod 700 ~/.ssh
chmod 600 ~/.ssh/authorized_keys
```

秘密鍵をPiやrepositoryへコピーしない。復旧後は公開鍵認証で再接続できることを確認してから
一時経路を外す。

## 更新作業

ポンプ、ファン、12V電源、水回りを外した保守状態で行う。

```bash
sudo apt update
sudo apt full-upgrade
sudo reboot
```

復帰後に診断を実施する。自動再起動は、将来のactuator安全状態と復帰条件が確定するまで
有効化しない。

