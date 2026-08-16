# Hardware References

メーカー、販売元、部品メーカーが公開した資料の原本を保存する。

購入済み資料の検索と設計用抜粋は[`parts-index.md`](parts-index.md)を参照する。

ディレクトリを深くしないため、全モジュールの資料をこのフォルダへ置き、ファイル名の先頭で分類する。

## ファイル名

```text
<module>_<part-number>_<document>_<revision>.<ext>
```

`module` は次から選ぶ。

- `common`: 複数モジュールで使う部品、コネクタ、電源など
- `main`: Raspberry Pi、表示器、MAIN周辺部品
- `switch`: SWITCH BOX
- `analog`: ANALOG / SENSOR BOX
- `power`: POWER / PUMP BOX

例:

```text
main_st7789v3_panel-datasheet_tst017qvbg-01_v1.0.pdf
power_tbd62083apg_datasheet_rev4.pdf
analog_ads1015_datasheet_sbas473.pdf
common_mcp23017_datasheet_ds20001952.pdf
```

## 保存ルール

- 可能ならメーカーの一次資料を保存する。
- 販売ページをPDF化したものは、ファイル名に`product-page`を含める。
- 型番不明の類似品資料は、ファイル名に`reference-only`を含める。
- ダウンロードした原本は編集しない。
- 出典URL、確認日、採用品との一致状況は`../bom.md`または該当モジュール文書に記録する。
- 資料が類似品のものなら、採用品の確定資料として扱わない。
