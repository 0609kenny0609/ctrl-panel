# Hardware Evidence

手元にある実物の写真、寸法、電圧・電流測定、試験結果を保存する。

ディレクトリを深くしないため、全モジュールの記録をこのフォルダへ置き、ファイル名の先頭で分類する。

## ファイル名

```text
<module>_<part-or-subject>_<record>_<yyyy-mm-dd>.<ext>
```

例:

```text
main_st7789v3_front_2026-08-16.jpg
main_st7789v3_back_2026-08-16.jpg
main_st7789v3_dimensions_2026-08-16.md
power_wp310b-120_current-test_2026-08-20.csv
common_i2c-cable_continuity_2026-08-20.csv
```

## 保存ルール

- 元写真は、読める範囲で縮小・再圧縮せず保存する。
- 写真には可能なら定規、ノギス、部品表記、端子表記を含める。
- 寸法には測定器と測定日を記録する。
- 電気測定には電源電圧、電流制限、負荷状態、測定器を記録する。
- 推測値と実測値を混ぜない。未測定値は`TBD`とする。
- 回路図や清書した配線図はここではなく`../drawings/`へ保存する。

