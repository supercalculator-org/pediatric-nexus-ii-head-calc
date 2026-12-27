[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

# 0 vs 1 punto: cuatro conjuntos regionales llevan el Pediatric NEXUS II Head CT a ambos lados del umbral

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-08-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite o descargue este repositorio mediante los tres DOI registrados arriba.

**Misma regla de 7 pasos: China continental y la UE quedan en 0 puntos del lado seguro; Norteamérica y Asia-Pacífico/Otros pasan a 1 punto del lado de alerta.**

| Campo | Valor |
| --- | --- |
| Tipo de contenido | `data_trend_report` (trend) |
| Dominio | Health & Clinical / 医学临床 (`HC`) |
| Subcategoría | OB/GYN & Pediatrics / 妇产与儿科 (`HC-08`) |
| Calculadoras relacionadas | 2 |
| ID del artículo | `TRD-02584` |
| Licencia | MIT © TRANSCEND DATA LLC |

## Conclusiones clave

> La diferencia no es un gradiente continuo: es un cruce de umbral 0→1. 0 puntos = ninguna variable de riesgo activada; 1 punto = al menos una presente, por lo que se sale de la ruta de bajo riesgo.

### Preguntas respondidas en el informe completo

- **¿Qué mide el Pediatric NEXUS II Head CT decision instrument?**
- **¿Por qué se habla de contraste entre 0 y 1?**
- **¿Por qué Norteamérica y Asia-Pacífico/Otros obtienen 1 punto?**
- **¿Puedo usar este resultado para decidir si mi hijo necesita una TC?**

## Matriz de fórmulas y parámetros

### Entradas

| Calculadora | Clave de entrada | Tipo | Valor por defecto | Unidad | Unidades permitidas |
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

### Salidas

| Calculadora | Clave de salida | Unidad | Precisión | Salida principal |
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

### Fórmulas principales (extraídas de los pasos en src/)

| Calculadora | Fórmula |
| --- | --- |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `skull_fracture (0/1)` |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `altered_mental_status (0/1)` |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `loc (0/1)` |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `vomiting (0/1)` |
| `e4-life_support-07-014--hc-4441` | `T_set = f(v, unit)` |
| `e4-life_support-07-014--hc-4441` | `T_amb = f(v, unit)` |
| `e4-life_support-07-014--hc-4441` | `t_warm = f(v, unit)` |
| `e4-life_support-07-014--hc-4441` | `U = f(v, unit)` |

## Calculadoras relacionadas

Cada calculadora inferior es una implementación real sin dependencias externas en `src/`.

- **[Instrumento de decisión de TAC craneal NEXUS II pediátrico para traumatismo cerrado](https://www.supercalculator.top/es/calc/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509)** — `HC-1509` / `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509`
  - Entradas: skull_fracture (empty), altered_mental_status (empty), loc (empty), vomiting (empty), severe_headache (empty)
  - Salidas: nexus_score (points), risk_category (category)
  - Referencia normativa: `REF-HC-08` · Código fuente: `src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.js`, `src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.py`
- **[Calculadora IEC 60601-2-19: tiempo de calentamiento y uniformidad térmica en régimen estable de incubadoras](https://www.supercalculator.top/es/calc/e4-life_support-07-014--hc-4441)** — `HC-4441` / `e4-life_support-07-014--hc-4441`
  - Entradas: setpoint_temp (°C), ambient_temp (°C), warmup_time (min), temp_uniformity (°C), temp_fluctuation (°C), sensor_accuracy (°C), relative_humidity (%), device_mode (-)
  - Salidas: composite_margin_index (%), normalized_warmup_time (min), warmup_rate (°C/min), warmup_margin_pct (%), uniformity_margin_pct (%), fluctuation_margin_pct (%), composite_risk_index (-), measurement_uncertainty (°C)
  - Referencia normativa: `EXT4-IEC60601-2-19` · Código fuente: `src/e4-life_support-07-014--hc-4441.js`, `src/e4-life_support-07-014--hc-4441.py`

## Estructura del repositorio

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

## Informe completo

- Informe completo (informe de comparación de datos): [https://www.supercalculator.top/es/insights/pediatric-nexus-ii-head-ct-region-parameter-comparison](https://www.supercalculator.top/es/insights/pediatric-nexus-ii-head-ct-region-parameter-comparison)

## Ejecución rápida

```bash
# Ejecutar todas las calculadoras con sus sample_cases
node src/run_all.js

# Una calculadora (Node, CommonJS)
node -e 'const {calculate}=require("./src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.js"); console.log(calculate({"skull_fracture":0,"altered_mental_status":0,"loc":0,"vomiting":0,"severe_headache":0}, {"skull_fracture":"empty","altered_mental_status":"empty","loc":"empty","vomiting":"empty","severe_headache":"empty"}));'

# Una calculadora (Python)
python -c "import runpy; m=runpy.run_path('src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.py'); print(m['calculate']({'skull_fracture': 0, 'altered_mental_status': 0, 'loc': 0, 'vomiting': 0, 'severe_headache': 0}, {'skull_fracture': 'empty', 'altered_mental_status': 'empty', 'loc': 'empty', 'vomiting': 'empty', 'severe_headache': 'empty'}))"
```

## Cita y DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licencia

MIT © TRANSCEND DATA LLC. Véase LICENSE.
