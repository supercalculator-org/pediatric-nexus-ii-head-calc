[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 分 vs 1 分：4 組地區引數把 Pediatric NEXUS II 頭顱 CT 決策推到閾值兩側

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-08-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**同一套 7 步規則，中國大陸與歐盟引數落在 0 分安全側，北美與亞太/其他引數落在 1 分警示側。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Health & Clinical / 医学临床 (`HC`) |
| 二級子類 | OB/GYN & Pediatrics / 妇产与儿科 (`HC-08`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-02584` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> 本次實測的差異不是連續數值梯度，而是 0→1 的閾值跨越：0 分代表未觸發風險變數，1 分代表至少觸發一項，按規則不再屬於低風險組。

### 完整報告中的高頻問題

- **Pediatric NEXUS II 頭顱 CT 決策工具測的是什麼？**
- **為什麼 0 分和 1 分被說成“反差”？**
- **北美和亞太/其他引數為什麼是 1 分？**
- **我能直接用這個結果決定孩子要不要做 CT 嗎？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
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

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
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

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `skull_fracture (0/1)` |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `altered_mental_status (0/1)` |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `loc (0/1)` |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `vomiting (0/1)` |
| `e4-life_support-07-014--hc-4441` | `T_set = f(v, unit)` |
| `e4-life_support-07-014--hc-4441` | `T_amb = f(v, unit)` |
| `e4-life_support-07-014--hc-4441` | `t_warm = f(v, unit)` |
| `e4-life_support-07-014--hc-4441` | `U = f(v, unit)` |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[兒科 NEXUS II 頭顱 CT 決策評分計算器](https://www.supercalculator.top/zh-tw/calc/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509)** — `HC-1509` / `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509`
  - 輸入參數: skull_fracture (empty), altered_mental_status (empty), loc (empty), vomiting (empty), severe_headache (empty)
  - 輸出結果: nexus_score (points), risk_category (category)
  - 標準依據: `REF-HC-08` · 原始碼: `src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.js`, `src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.py`
- **[IEC 60601-2-19 嬰兒培養箱升溫時間與穩態溫度均勻性計算器](https://www.supercalculator.top/zh-tw/calc/e4-life_support-07-014--hc-4441)** — `HC-4441` / `e4-life_support-07-014--hc-4441`
  - 輸入參數: setpoint_temp (°C), ambient_temp (°C), warmup_time (min), temp_uniformity (°C), temp_fluctuation (°C), sensor_accuracy (°C), relative_humidity (%), device_mode (-)
  - 輸出結果: composite_margin_index (%), normalized_warmup_time (min), warmup_rate (°C/min), warmup_margin_pct (%), uniformity_margin_pct (%), fluctuation_margin_pct (%), composite_risk_index (-), measurement_uncertainty (°C)
  - 標準依據: `EXT4-IEC60601-2-19` · 原始碼: `src/e4-life_support-07-014--hc-4441.js`, `src/e4-life_support-07-014--hc-4441.py`

## 儲存庫結構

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

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/pediatric-nexus-ii-head-ct-region-parameter-comparison](https://www.supercalculator.top/zh-tw/insights/pediatric-nexus-ii-head-ct-region-parameter-comparison)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.js"); console.log(calculate({"skull_fracture":0,"altered_mental_status":0,"loc":0,"vomiting":0,"severe_headache":0}, {"skull_fracture":"empty","altered_mental_status":"empty","loc":"empty","vomiting":"empty","severe_headache":"empty"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.py'); print(m['calculate']({'skull_fracture': 0, 'altered_mental_status': 0, 'loc': 0, 'vomiting': 0, 'severe_headache': 0}, {'skull_fracture': 'empty', 'altered_mental_status': 'empty', 'loc': 'empty', 'vomiting': 'empty', 'severe_headache': 'empty'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
