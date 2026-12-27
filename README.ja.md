[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 0点 vs 1点：4つの地域パラメータが小児NEXUS II頭部CT決定規則を閾値の両側に分ける

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-08-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**同じ7ステップ規則で、中国本土とEUは0点の安全側、北米とアジア太平洋/その他は1点の警告側に分かれた。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Health & Clinical / 医学临床 (`HC`) |
| サブカテゴリ | OB/GYN & Pediatrics / 妇产与儿科 (`HC-08`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-02584` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 今回の差は連続的な数値勾配ではなく、0→1の閾値越えです。0点はリスク変数が未発火、1点は少なくとも1つ発火し、低リスク経路から外れることを意味します。

### 本レポートで回答するよくある質問

- **小児NEXUS II頭部CT決定ツールは何を測りますか？**
- **なぜ0点と1点が「反差」と呼ばれるのですか？**
- **北米とアジア太平洋/その他が1点なのはなぜですか？**
- **この結果だけで子どものCT要否を決められますか？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
| --- | --- | --- | ---: | --- | --- |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `skull_fracture` | select | 0 | empty | empty |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `altered_mental_status` | select | 0 | empty | empty |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `loc` | select | 0 | empty | empty |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `vomiting` | select | 0 | empty | empty |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `severe_headache` | select | 0 | empty | empty |
| `e4-life_support-07-014--hc-4441` | `setpoint_temp` | number | 32 | °C | °C, °F, K |
| `e4-life_support-07-014--hc-4441` | `ambient_temp` | number | 21 | °C | °C, °F, K |
| `e4-life_support-07-014--hc-4441` | `warmup_time` | number | 20 | min | min, s, h |
| `e4-life_support-07-014--hc-4441` | `temp_uniformity` | number | 0.5 | °C | °C, °F |
| `e4-life_support-07-014--hc-4441` | `temp_fluctuation` | number | 0.3 | °C | °C, °F |
| `e4-life_support-07-014--hc-4441` | `sensor_accuracy` | number | 0.1 | °C | °C, °F |
| `e4-life_support-07-014--hc-4441` | `relative_humidity` | number | 60 | % | % |
| `e4-life_support-07-014--hc-4441` | `device_mode` | select | incubator | - | - |

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
| --- | --- | --- | ---: | :---: |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `nexus_score` | points | 0 | ✓ |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `risk_category` | category | 0 |  |
| `e4-life_support-07-014--hc-4441` | `composite_margin_index` | % | 2 | ✓ |
| `e4-life_support-07-014--hc-4441` | `normalized_warmup_time` | min | 3 |  |
| `e4-life_support-07-014--hc-4441` | `warmup_rate` | °C/min | 4 |  |
| `e4-life_support-07-014--hc-4441` | `warmup_margin_pct` | % | 2 |  |
| `e4-life_support-07-014--hc-4441` | `uniformity_margin_pct` | % | 2 |  |
| `e4-life_support-07-014--hc-4441` | `fluctuation_margin_pct` | % | 2 |  |
| `e4-life_support-07-014--hc-4441` | `composite_risk_index` | - | 4 |  |
| `e4-life_support-07-014--hc-4441` | `measurement_uncertainty` | °C | 4 |  |

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `skull_fracture (0/1)` |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `altered_mental_status (0/1)` |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `loc (0/1)` |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `vomiting (0/1)` |
| `e4-life_support-07-014--hc-4441` | `T_set = f(v, unit)` |
| `e4-life_support-07-014--hc-4441` | `T_amb = f(v, unit)` |
| `e4-life_support-07-014--hc-4441` | `t_warm = f(v, unit)` |
| `e4-life_support-07-014--hc-4441` | `U = f(v, unit)` |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[小児 NEXUS II 頭部CT判断インスツルメント（鈍的外傷）](https://www.supercalculator.top/ja/calc/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509)** — `HC-1509` / `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509`
  - 入力パラメータ: skull_fracture (empty), altered_mental_status (empty), loc (empty), vomiting (empty), severe_headache (empty)
  - 出力結果: nexus_score (points), risk_category (category)
  - 準拠規格: `REF-HC-08` · ソース: `src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.js`, `src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.py`
- **[IEC 60601-2-19 保育器 昇温時間・定常温度均一性計算機](https://www.supercalculator.top/ja/calc/e4-life_support-07-014--hc-4441)** — `HC-4441` / `e4-life_support-07-014--hc-4441`
  - 入力パラメータ: setpoint_temp (°C), ambient_temp (°C), warmup_time (min), temp_uniformity (°C), temp_fluctuation (°C), sensor_accuracy (°C), relative_humidity (%), device_mode (-)
  - 出力結果: composite_margin_index (%), normalized_warmup_time (min), warmup_rate (°C/min), warmup_margin_pct (%), uniformity_margin_pct (%), fluctuation_margin_pct (%), composite_risk_index (-), measurement_uncertainty (°C)
  - 準拠規格: `EXT4-IEC60601-2-19` · ソース: `src/e4-life_support-07-014--hc-4441.js`, `src/e4-life_support-07-014--hc-4441.py`

## リポジトリ構成

```text
0-vs-1-point-four-regional-parameter-sets-split-pediatric-nexus-ii-head-ct-at/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/pediatric-nexus-ii-head-ct-region-parameter-comparison](https://www.supercalculator.top/ja/insights/pediatric-nexus-ii-head-ct-region-parameter-comparison)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.js"); console.log(calculate({"skull_fracture":0,"altered_mental_status":0,"loc":0,"vomiting":0,"severe_headache":0}, {"skull_fracture":"empty","altered_mental_status":"empty","loc":"empty","vomiting":"empty","severe_headache":"empty"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.py'); print(m['calculate']({'skull_fracture': 0, 'altered_mental_status': 0, 'loc': 0, 'vomiting': 0, 'severe_headache': 0}, {'skull_fracture': 'empty', 'altered_mental_status': 'empty', 'loc': 'empty', 'vomiting': 'empty', 'severe_headache': 'empty'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
