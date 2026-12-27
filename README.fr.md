[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# 0 vs 1 point : quatre jeux de paramètres régionaux placent le Pediatric NEXUS II Head CT de part et d'autre du seuil

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-08-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Même règle en 7 étapes : la Chine continentale et l'UE restent à 0 point du côté sûr ; l'Amérique du Nord et l'Asie-Pacifique/Autres passent à 1 point du côté alerte.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Health & Clinical / 医学临床 (`HC`) |
| Sous-catégorie | OB/GYN & Pediatrics / 妇产与儿科 (`HC-08`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-02584` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> L'écart n'est pas un gradient continu : c'est un franchissement de seuil 0→1. 0 point = aucune variable de risque déclenchée ; 1 point = au moins une variable présente, donc sortie du parcours à faible risque.

### Questions traitées dans le rapport complet

- **Que mesure le Pediatric NEXUS II Head CT decision instrument ?**
- **Pourquoi parle-t-on de contraste entre 0 et 1 ?**
- **Pourquoi l'Amérique du Nord et l'Asie-Pacifique/Autres obtiennent-elles 1 point ?**
- **Puis-je utiliser ce résultat pour décider si mon enfant doit passer une TDM ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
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

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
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

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `skull_fracture (0/1)` |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `altered_mental_status (0/1)` |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `loc (0/1)` |
| `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509` | `vomiting (0/1)` |
| `e4-life_support-07-014--hc-4441` | `T_set = f(v, unit)` |
| `e4-life_support-07-014--hc-4441` | `T_amb = f(v, unit)` |
| `e4-life_support-07-014--hc-4441` | `t_warm = f(v, unit)` |
| `e4-life_support-07-014--hc-4441` | `U = f(v, unit)` |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Instrument de décision TDM crânienne NEXUS II pédiatrique pour traumatisme fermé](https://www.supercalculator.top/fr/calc/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509)** — `HC-1509` / `pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509`
  - Entrées: skull_fracture (empty), altered_mental_status (empty), loc (empty), vomiting (empty), severe_headache (empty)
  - Sorties: nexus_score (points), risk_category (category)
  - Référence normative: `REF-HC-08` · Source: `src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.js`, `src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.py`
- **[Calculateur IEC 60601-2-19 : temps de montée et uniformité thermique en régime établi des incubateurs](https://www.supercalculator.top/fr/calc/e4-life_support-07-014--hc-4441)** — `HC-4441` / `e4-life_support-07-014--hc-4441`
  - Entrées: setpoint_temp (°C), ambient_temp (°C), warmup_time (min), temp_uniformity (°C), temp_fluctuation (°C), sensor_accuracy (°C), relative_humidity (%), device_mode (-)
  - Sorties: composite_margin_index (%), normalized_warmup_time (min), warmup_rate (°C/min), warmup_margin_pct (%), uniformity_margin_pct (%), fluctuation_margin_pct (%), composite_risk_index (-), measurement_uncertainty (°C)
  - Référence normative: `EXT4-IEC60601-2-19` · Source: `src/e4-life_support-07-014--hc-4441.js`, `src/e4-life_support-07-014--hc-4441.py`

## Structure du dépôt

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

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/pediatric-nexus-ii-head-ct-region-parameter-comparison](https://www.supercalculator.top/fr/insights/pediatric-nexus-ii-head-ct-region-parameter-comparison)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.js"); console.log(calculate({"skull_fracture":0,"altered_mental_status":0,"loc":0,"vomiting":0,"severe_headache":0}, {"skull_fracture":"empty","altered_mental_status":"empty","loc":"empty","vomiting":"empty","severe_headache":"empty"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509.py'); print(m['calculate']({'skull_fracture': 0, 'altered_mental_status': 0, 'loc': 0, 'vomiting': 0, 'severe_headache': 0}, {'skull_fracture': 'empty', 'altered_mental_status': 'empty', 'loc': 'empty', 'vomiting': 'empty', 'severe_headache': 'empty'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
