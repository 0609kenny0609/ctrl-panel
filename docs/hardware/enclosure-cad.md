# Enclosure CAD Workflow

Status: `WORKING-BASELINE`
Date: `2026-08-19`

## Scope

CTRL/PANEL v0.1の3Dプリント筐体、交換式フェイスプレート、ユニバーサル基板トレー、部品固定具を再現可能な形で設計する。

回路と配線は当面ユニバーサル基板と手配線を使用する。3Dプリントは筐体と機械構造に限定し、PCB製造サービスを前提にしない。

## Tooling decision

- Blender 5.2 LTSを主ツールとする。
- 製造形状はBlender Pythonで完全再生成する。
- 寸法パラメータはJSONへmm単位で保存する。
- PythonとJSONを設計の正本とし、`.blend`、STL、レンダーは生成物とする。
- Blender GUIでの検討結果は、確定時に生成スクリプトまたはパラメータへ戻す。
- Blender MCPは初期構成へ含めない。レビュー可能なローカルPythonをCLI実行する。

## Repository layout

```text
cad/
  parameters/   dimension inputs in mm
  models/       Blender Python generators
  scripts/      repeatable build entry points
  previews/     selected review images tracked by Git
  generated/    local .blend / STL outputs, ignored
  renders/      local generated renders, ignored
```

## Required workflow

1. 実部品をノギスで測定し、測定値と対象部品を記録する。
2. JSONへ外寸、穴径、クリアランスなどの入力値を保存する。
3. Blender Pythonからモデルを再生成する。
4. 外寸、穴径、肉厚、干渉、開口、メッシュ閉鎖性を検査する。
5. 多方向画像と必要な断面画像を確認する。
6. 穴確認用パネルを先に造形する。
7. 実物合わせ後に筐体、パネル、基板トレーを確定する。

推測した部品寸法を製造用モデルへ固定しない。不明値は`TBD`のまま扱う。

## Initial verification

環境確認用モデルは60 × 40 × 15mm、壁厚2mm、底厚2mmの角丸トレーとする。Blender 5.2 LTSのバックグラウンド実行から`.blend`、STL、PNGを生成し、外寸60 × 40 × 15mmを確認済み。

このモデルは造形環境の確認専用で、CTRL/PANELの製品筐体ではない。

## Enclosure principles

- 背面ケース、交換式フェイスプレート、基板トレーを分離する。
- 基板をケースへ直接固定せず、交換可能なトレーを優先する。
- 前面パネルは繰り返し開閉可能な機械固定とする。
- SLA樹脂では熱圧入インサートを前提にせず、キャプティブナットを優先する。
- スイッチ操作荷重を薄い化粧面だけで受けない。
- POWER/PUMPでは水・配管・12V端子とロジック基板の間に隔壁と滴下経路を設ける。
- DIY筐体へ露出AC100Vを入れない。

## Next model

最初の実機モデルはSWITCH BOXとする。四つのON-OFF-ONトグル、三つのイベントキー、BUS IN/OUT、ユニバーサル基板トレーを対象にする。正確なモデル開始条件は、実部品と基板の採寸完了である。
