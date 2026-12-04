# .chiban ファイル仕様(転記表アプリ・変遷図アプリ共通)

拡張子 `.chiban`。中身は UTF-8 の JSON。旧 `.json` も読み込める。

```json
{
  "app": "chiban-bundle",
  "ver": 1,
  "meta": { "hensenSavedAt": "2026-12-04T02:00:00.000Z" },
  "common": { "sheets": [ { "name": "3859-7", "rows": [ [セル, セル, …], … ] } ] },
  "tenki":  { /* 転記表アプリ専用。変遷図アプリは触らず、そのまま書き戻す */ },
  "hensen": { "ver": 4, "basis": "…", "data": { /* 図 */ }, "settings": { /* 色・用紙など */ } }
}
```

- `common` = 転記表(Excelの各シートを二次元配列にしたもの)。**書き換えるのは転記表アプリだけ**。
- `tenki` = 転記表アプリ専用の情報。**書き換えるのは転記表アプリだけ**。
- `hensen` = 変遷図アプリ専用。**書き換えるのは変遷図アプリだけ**。`basis` は図を作ったときの `common` の指紋。
- 各アプリは、自分の持ち分以外のキーを**読み込んだまま書き戻す**(未知のキーも消さない)。
- `app` が `chiban-bundle` 以外のファイルは読み込まない。

## Windows への登録(両アプリのインストーラーで同じ内容にする)

既定のアプリは決めず(`.chiban` の既定値は空)、「プログラムから開く」で選ぶ運用。

| 項目 | 内容 |
|---|---|
| アイコン | `%APPDATA%\ChibanCommon\chiban-file.ico`(両アプリで共有。`assets/chiban-file.ico`) |
| `HKCU\Software\Classes\.chiban\DefaultIcon` | 上記 ico のパス |
| `HKCU\Software\Classes\.chiban\OpenWithProgids` | 値名 = 各アプリの ProgID(変遷図は `ChibanHensen.File`、転記表は別名にする) |
| ProgID の `shell\open\command` | `"アプリのexe" "%1"` |

`installer/hensen.iss` が変遷図側の実装例。転記表アプリのインストーラーにも、ProgID だけ変えて同じ記述を入れる。
