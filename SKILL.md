---
name: 0-vs-1-point-four-regional-parameter-sets-split-pediatric-nexus-ii-head-ct-at
description: 'Data comparison report: 0 vs 1 Point: Four Regional Parameter Sets Split Pediatric NEXUS II Head CT at the Threshold. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0 vs 1 Point: Four Regional Parameter Sets Split Pediatric NEXUS II Head CT at the Threshold'
  - 'Pediatric NEXUS II'
  - 'head CT decision instrument'
  - 'pediatric blunt trauma'
  - 'regional parameter comparison'
  - 'clinical decision rule'
  - 'pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509'
  - 'e4-life_support-07-014--hc-4441'
---

# 0 vs 1 Point: Four Regional Parameter Sets Split Pediatric NEXUS II Head CT at the Threshold

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-08-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Same 7-step rule, two outcomes: Mainland China and the EU land at 0 points on the safe side; North America and Asia-Pacific/Other land at 1 point on the warning side.

Domain: **Health & Clinical / 医学临床** (`HC`), sub-category `HC-08` (OB/GYN & Pediatrics). Article `TRD-02584`, key `pediatric-nexus-ii-head-ct-region-parameter-comparison`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `HC-1509` — Pediatric NEXUS II Head CT Decision Instrument for Blunt Trauma

- Slug: `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` · Site: https://www.supercalculator.top/calc/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509 · Standard: `REF-HC-08`
- Source: `src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.js` / `src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.py`
- Inputs:
  - `skull_fracture` (select, default `0`, unit `empty`, allowed: empty)
  - `altered_mental_status` (select, default `0`, unit `empty`, allowed: empty)
  - `loc` (select, default `0`, unit `empty`, allowed: empty)
  - `vomiting` (select, default `0`, unit `empty`, allowed: empty)
  - `severe_headache` (select, default `0`, unit `empty`, allowed: empty)
- Outputs:
  - `nexus_score` (unit `points`, precision 0, PRIMARY)
  - `risk_category` (unit `category`, precision 0)
- Formulas:
  - `skull_fracture (0/1)`
  - `altered_mental_status (0/1)`
  - `loc (0/1)`
  - `vomiting (0/1)`

### `HC-4441` — IEC 60601-2-19 Infant Incubator Warm-up Time & Steady-State Temperature Uniformity Calculator

- Slug: `e4-life_support-07-014--hc-4441` · Site: https://www.supercalculator.top/calc/e4-life_support-07-014--hc-4441 · Standard: `EXT4-IEC60601-2-19`
- Source: `src/e4-life_support-07-014--hc-4441.js` / `src/e4-life_support-07-014--hc-4441.py`
- Inputs:
  - `setpoint_temp` (number, default `32`, unit `°C`, allowed: °C / °F / K)
  - `ambient_temp` (number, default `21`, unit `°C`, allowed: °C / °F / K)
  - `warmup_time` (number, default `20`, unit `min`, allowed: min / s / h)
  - `temp_uniformity` (number, default `0.5`, unit `°C`, allowed: °C / °F)
  - `temp_fluctuation` (number, default `0.3`, unit `°C`, allowed: °C / °F)
  - `sensor_accuracy` (number, default `0.1`, unit `°C`, allowed: °C / °F)
  - `relative_humidity` (number, default `60`, unit `%`, allowed: %)
  - `device_mode` (select, default `incubator`, unit `-`, allowed: -)
- Outputs:
  - `composite_margin_index` (unit `%`, precision 2, PRIMARY)
  - `normalized_warmup_time` (unit `min`, precision 3)
  - `warmup_rate` (unit `°C/min`, precision 4)
  - `warmup_margin_pct` (unit `%`, precision 2)
  - `uniformity_margin_pct` (unit `%`, precision 2)
  - `fluctuation_margin_pct` (unit `%`, precision 2)
  - `composite_risk_index` (unit `-`, precision 4)
  - `measurement_uncertainty` (unit `°C`, precision 4)
- Formulas:
  - `T_set = f(v, unit)`
  - `T_amb = f(v, unit)`
  - `t_warm = f(v, unit)`
  - `U = f(v, unit)`

## When to use

- Answering quantitative questions in Health & Clinical / OB/GYN & Pediatrics, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.js"); console.log(calculate({"skull_fracture":0,"altered_mental_status":0,"loc":0,"vomiting":0,"severe_headache":0}, {"skull_fracture":"empty","altered_mental_status":"empty","loc":"empty","vomiting":"empty","severe_headache":"empty"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.py'); print(m['calculate']({'skull_fracture': 0, 'altered_mental_status': 0, 'loc': 0, 'vomiting': 0, 'severe_headache': 0}, {'skull_fracture': 'empty', 'altered_mental_status': 'empty', 'loc': 'empty', 'vomiting': 'empty', 'severe_headache': 'empty'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/pediatric-nexus-ii-head-ct-region-parameter-comparison
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
