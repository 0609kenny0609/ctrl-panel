# CTRL/PANEL CAD

Blender 5.2 LTS を Python から実行し、寸法パラメータから3Dプリント用モデルを再生成する。

## Source of truth

- `parameters/`: mm単位の設計値
- `models/`: Blender Pythonによる形状生成
- `scripts/`: Windowsからの再生成エントリーポイント
- `previews/`: Gitで保持する代表確認画像
- `generated/`: `.blend` / `.stl`生成物（Git管理外）
- `renders/`: 確認レンダー（Git管理外）

GUIで生成物を確認・試編集してもよいが、確定変更はパラメータまたは生成スクリプトへ戻す。

## Smoke test

PowerShellで次を実行する。

```powershell
.\cad\scripts\build-smoke-test.ps1
```

成功すると以下を生成する。

- `cad/generated/smoke-test.blend`
- `cad/generated/smoke-test-body.stl`
- `cad/renders/smoke-test.png`

これは環境確認専用の60 × 40 × 15 mmトレーであり、製品設計ではない。

代表画像は `previews/smoke-test.png` に保存する。設計が変わった場合は再生成後、レビュー対象として残す画像だけを手動で更新する。

## Environment baseline

- Blender `5.2.0 LTS`
- Windows x64 installer build
- Blender Python APIをCLIから実行
- 設計値の単位はmm
- `.blend`を正本にせず、JSONとPythonから再生成する

筐体CADの運用方針は `docs/hardware/enclosure-cad.md` を参照する。
