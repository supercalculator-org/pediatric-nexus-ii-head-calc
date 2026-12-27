[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 分 vs 1 分：4 组地区参数把 Pediatric NEXUS II 头颅 CT 决策推到阈值两侧

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-08-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**同一套 7 步规则，中国大陆与欧盟参数落在 0 分安全侧，北美与亚太/其他参数落在 1 分警示侧。**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | Health & Clinical / 医学临床 (`HC`) |
| 二级子类 | OB/GYN & Pediatrics / 妇产与儿科 (`HC-08`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-02584` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> 本次实测的差异不是连续数值梯度，而是 0→1 的阈值跨越：0 分代表未触发风险变量，1 分代表至少触发一项，按规则不再属于低风险组。

### 完整报告中的高频问题

- **Pediatric NEXUS II 头颅 CT 决策工具测的是什么？**
- **为什么 0 分和 1 分被说成“反差”？**
- **北美和亚太/其他参数为什么是 1 分？**
- **我能直接用这个结果决定孩子要不要做 CT 吗？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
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

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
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

### 核心公式（摘自 src/ 分步计算）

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

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[儿科 NEXUS II 头颅 CT 决策评分计算器](https://www.supercalculator.top/zh-cn/calc/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509)** — `HC-1509` / `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509`
  - 输入参数: skull_fracture (empty), altered_mental_status (empty), loc (empty), vomiting (empty), severe_headache (empty)
  - 输出结果: nexus_score (points), risk_category (category)
  - 标准依据: `REF-HC-08` · 源码: `src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.js`, `src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.py`
- **[IEC 60601-2-19 婴儿培养箱升温时间与稳态温度均匀性计算器](https://www.supercalculator.top/zh-cn/calc/e4-life_support-07-014--hc-4441)** — `HC-4441` / `e4-life_support-07-014--hc-4441`
  - 输入参数: setpoint_temp (°C), ambient_temp (°C), warmup_time (min), temp_uniformity (°C), temp_fluctuation (°C), sensor_accuracy (°C), relative_humidity (%), device_mode (-)
  - 输出结果: composite_margin_index (%), normalized_warmup_time (min), warmup_rate (°C/min), warmup_margin_pct (%), uniformity_margin_pct (%), fluctuation_margin_pct (%), composite_risk_index (-), measurement_uncertainty (°C)
  - 标准依据: `EXT4-IEC60601-2-19` · 源码: `src/e4-life_support-07-014--hc-4441.js`, `src/e4-life_support-07-014--hc-4441.py`

## 仓库结构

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

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/pediatric-nexus-ii-head-ct-region-parameter-comparison](https://www.supercalculator.top/zh-cn/insights/pediatric-nexus-ii-head-ct-region-parameter-comparison)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.js"); console.log(calculate({"skull_fracture":0,"altered_mental_status":0,"loc":0,"vomiting":0,"severe_headache":0}, {"skull_fracture":"empty","altered_mental_status":"empty","loc":"empty","vomiting":"empty","severe_headache":"empty"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.py'); print(m['calculate']({'skull_fracture': 0, 'altered_mental_status': 0, 'loc': 0, 'vomiting': 0, 'severe_headache': 0}, {'skull_fracture': 'empty', 'altered_mental_status': 'empty', 'loc': 'empty', 'vomiting': 'empty', 'severe_headache': 'empty'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。
