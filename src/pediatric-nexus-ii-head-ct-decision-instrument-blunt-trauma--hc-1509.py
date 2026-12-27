# Auto-exported from items_workspaces/HC-1509.json -> implementation.python_code
# Calculator HC-1509 | slug pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509 | https://www.supercalculator.top/calc/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509
# Standard ref: REF-HC-08
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    inputs = inputs or {}
    units = units or {}
    steps = []
    state = {'n': 0}

    def push(key, formula, substituted, value, unit):
        state['n'] += 1
        steps.append({
            'step_no': state['n'],
            'key': key,
            'formula': formula,
            'substituted': substituted,
            'value': value,
            'unit': unit,
        })

    def flag(k, default=0):
        v = inputs.get(k, default)
        try:
            return 1 if float(v) else 0
        except (TypeError, ValueError):
            return default

    sf = flag('skull_fracture')
    ams = flag('altered_mental_status')
    loc = flag('loc')
    vom = flag('vomiting')
    ha = flag('severe_headache')

    push('skull_fracture', 'skull_fracture (0/1)', f'skull_fracture={sf}', sf, 'points')
    push('altered_mental_status', 'altered_mental_status (0/1)', f'ams={ams}', ams, 'points')
    push('loc', 'loc (0/1)', f'loc={loc}', loc, 'points')
    push('vomiting', 'vomiting (0/1)', f'vomiting={vom}', vom, 'points')
    push('severe_headache', 'severe_headache (0/1)', f'headache={ha}', ha, 'points')

    score = sf + ams + loc + vom + ha
    push('nexus_score', 'score = sf + ams + loc + vom + ha',
         f'{sf}+{ams}+{loc}+{vom}+{ha}', score, 'points')

    if score == 0:
        category, status, idx = 0, 'safe', 0
    elif score == 1:
        category, status, idx = 1, 'warning', 1
    else:
        category, status, idx = 2, 'critical', 2
    push('risk_category', 'category = f(score)', f'score={score} -> cat={category}', category, 'category')

    return {
        'outputs': {'nexus_score': score, 'risk_category': category},
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx,
    }

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'skull_fracture': 0, 'altered_mental_status': 0, 'loc': 0, 'vomiting': 0, 'severe_headache': 0}, {'skull_fracture': 'empty', 'altered_mental_status': 'empty', 'loc': 'empty', 'vomiting': 'empty', 'severe_headache': 'empty'}), ensure_ascii=False, indent=2))
