# Auto-exported from items_workspaces/HC-4441.json -> implementation.python_code
# Calculator HC-4441 | slug e4-life_support-07-014--hc-4441 | https://www.supercalculator.top/calc/e4-life_support-07-014--hc-4441
# Standard ref: EXT4-IEC60601-2-19
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs if isinstance(inputs, dict) else {}
    u = units if isinstance(units, dict) else {}

    def num(v, d):
        if isinstance(v, bool):
            return float(d)
        if isinstance(v, (int, float)) and math.isfinite(v):
            return float(v)
        return float(d)

    def rnd(v, d):
        p = 10.0 ** d
        x = v * p
        if x >= 0:
            return math.floor(x + 0.5) / p
        return math.ceil(x - 0.5) / p

    def abs_temp(v, unit):
        if unit in ('°F', 'F'):
            return (v - 32.0) * 5.0 / 9.0
        if unit == 'K':
            return v - 273.15
        return v

    def delta_temp(v, unit):
        if unit in ('°F', 'F'):
            return v * 5.0 / 9.0
        return v

    def to_min(v, unit):
        if unit == 's':
            return v / 60.0
        if unit == 'h':
            return v * 60.0
        return v

    steps = []

    def push(key, formula, substituted, value, unit):
        steps.append({
            'step_no': len(steps) + 1,
            'key': key,
            'formula': formula,
            'substituted': substituted,
            'value': value,
            'unit': unit
        })

    setpoint_c = abs_temp(num(inp.get('setpoint_temp'), 32), u.get('setpoint_temp') or '°C')
    ambient_c = abs_temp(num(inp.get('ambient_temp'), 21), u.get('ambient_temp') or '°C')
    warmup_min = to_min(num(inp.get('warmup_time'), 20), u.get('warmup_time') or 'min')
    uniformity_c = delta_temp(num(inp.get('temp_uniformity'), 0.5), u.get('temp_uniformity') or '°C')
    fluctuation_c = delta_temp(num(inp.get('temp_fluctuation'), 0.3), u.get('temp_fluctuation') or '°C')
    accuracy_c = delta_temp(num(inp.get('sensor_accuracy'), 0.1), u.get('sensor_accuracy') or '°C')
    rh = num(inp.get('relative_humidity'), 60)
    mode = inp.get('device_mode') or 'incubator'

    push('setpoint_temp', 'T_set = f(v, unit)', str(num(inp.get('setpoint_temp'), 32)) + ' ' + (u.get('setpoint_temp') or '°C') + ' -> ' + str(rnd(setpoint_c, 3)) + ' °C', rnd(setpoint_c, 3), '°C')
    push('ambient_temp', 'T_amb = f(v, unit)', str(num(inp.get('ambient_temp'), 21)) + ' ' + (u.get('ambient_temp') or '°C') + ' -> ' + str(rnd(ambient_c, 3)) + ' °C', rnd(ambient_c, 3), '°C')
    push('warmup_time', 't_warm = f(v, unit)', str(num(inp.get('warmup_time'), 20)) + ' ' + (u.get('warmup_time') or 'min') + ' -> ' + str(rnd(warmup_min, 3)) + ' min', rnd(warmup_min, 3), 'min')
    push('temp_uniformity', 'U = f(v, unit)', str(num(inp.get('temp_uniformity'), 0.5)) + ' ' + (u.get('temp_uniformity') or '°C') + ' -> ' + str(rnd(uniformity_c, 3)) + ' °C', rnd(uniformity_c, 3), '°C')
    push('temp_fluctuation', 'F = f(v, unit)', str(num(inp.get('temp_fluctuation'), 0.3)) + ' ' + (u.get('temp_fluctuation') or '°C') + ' -> ' + str(rnd(fluctuation_c, 3)) + ' °C', rnd(fluctuation_c, 3), '°C')
    push('sensor_accuracy', 'a = f(v, unit)', str(num(inp.get('sensor_accuracy'), 0.1)) + ' ' + (u.get('sensor_accuracy') or '°C') + ' -> ' + str(rnd(accuracy_c, 3)) + ' °C', rnd(accuracy_c, 3), '°C')
    push('relative_humidity', 'RH = 环境相对湿度', str(rh) + ' %', rh, '%')
    push('device_mode', 'mode = 设备类型', str(mode), 0, '')

    delta_t = setpoint_c - ambient_c
    delta_t_valid = True
    if delta_t <= 0.5:
        delta_t = 0.5
        delta_t_valid = False
    push('delta_t', 'ΔT = T_set − T_amb', str(rnd(setpoint_c, 2)) + ' − ' + str(rnd(ambient_c, 2)) + ' = ' + str(rnd(delta_t, 3)), rnd(delta_t, 3), '°C')

    rate = 0.0
    if warmup_min > 0:
        rate = delta_t / warmup_min
    push('warmup_rate', 'k = ΔT / t_warm', str(rnd(delta_t, 3)) + ' / ' + str(rnd(warmup_min, 3)) + ' = ' + str(rnd(rate, 4)), rnd(rate, 4), '°C/min')

    dt_ref = 11.0
    t_norm = 999.0
    if rate > 1e-9:
        t_norm = dt_ref / rate
    push('normalized_warmup_time', 't_norm = ΔT_ref / k', str(dt_ref) + ' / ' + str(rnd(rate, 4)) + ' = ' + str(rnd(t_norm, 3)), rnd(t_norm, 3), 'min')

    t_lim = 30.0
    u_lim = 0.8
    f_lim = 0.5
    push('limits', 'IEC 60601-2-19 限值', 'T_LIM=30 min, U_LIM=0.8 °C, F_LIM=0.5 °C', t_lim, 'min')

    r_t = t_norm / t_lim
    r_u = uniformity_c / u_lim
    r_f = fluctuation_c / f_lim
    push('ratio_warmup', 'r_T = t_norm / T_LIM', str(rnd(t_norm, 3)) + ' / ' + str(t_lim) + ' = ' + str(rnd(r_t, 4)), rnd(r_t, 4), '')
    push('ratio_uniformity', 'r_U = U / U_LIM', str(rnd(uniformity_c, 3)) + ' / ' + str(u_lim) + ' = ' + str(rnd(r_u, 4)), rnd(r_u, 4), '')
    push('ratio_fluctuation', 'r_F = F / F_LIM', str(rnd(fluctuation_c, 3)) + ' / ' + str(f_lim) + ' = ' + str(rnd(r_f, 4)), rnd(r_f, 4), '')

    risk_index = max(r_t, r_u, r_f)
    push('composite_risk_index', 'R = max(r_T, r_U, r_F)', 'max(' + str(rnd(r_t, 4)) + ', ' + str(rnd(r_u, 4)) + ', ' + str(rnd(r_f, 4)) + ') = ' + str(rnd(risk_index, 4)), rnd(risk_index, 4), '')

    margin_index = 100.0 * (1.0 - risk_index)
    if margin_index < -100:
        margin_index = -100.0
    if margin_index > 100:
        margin_index = 100.0
    push('composite_margin_index', 'M = 100 × (1 − R)', '100 × (1 − ' + str(rnd(risk_index, 4)) + ') = ' + str(rnd(margin_index, 2)), rnd(margin_index, 2), '%')

    m_t = (t_lim - t_norm) / t_lim * 100.0
    m_u = (u_lim - uniformity_c) / u_lim * 100.0
    m_f = (f_lim - fluctuation_c) / f_lim * 100.0
    push('warmup_margin_pct', 'm_T = (T_LIM − t_norm)/T_LIM × 100', '(' + str(t_lim) + ' − ' + str(rnd(t_norm, 3)) + ')/' + str(t_lim) + ' × 100 = ' + str(rnd(m_t, 2)), rnd(m_t, 2), '%')
    push('uniformity_margin_pct', 'm_U = (U_LIM − U)/U_LIM × 100', '(' + str(u_lim) + ' − ' + str(rnd(uniformity_c, 3)) + ')/' + str(u_lim) + ' × 100 = ' + str(rnd(m_u, 2)), rnd(m_u, 2), '%')
    push('fluctuation_margin_pct', 'm_F = (F_LIM − F)/F_LIM × 100', '(' + str(f_lim) + ' − ' + str(rnd(fluctuation_c, 3)) + ')/' + str(f_lim) + ' × 100 = ' + str(rnd(m_f, 2)), rnd(m_f, 2), '%')

    u_meas = math.sqrt(accuracy_c * accuracy_c + 0.05 * 0.05)
    push('measurement_uncertainty', 'u = √(a² + 0.05²)', '√(' + str(rnd(accuracy_c, 3)) + '² + 0.05²) = ' + str(rnd(u_meas, 4)), rnd(u_meas, 4), '°C')

    status = 'safe'
    idx = 0
    if risk_index > 1.0:
        status = 'critical'
        idx = 2
    elif risk_index > 0.8:
        status = 'warning'
        idx = 1
    if not delta_t_valid:
        status = 'critical'
        idx = 2

    outputs = {
        'composite_margin_index': rnd(margin_index, 2),
        'normalized_warmup_time': rnd(t_norm, 3),
        'warmup_rate': rnd(rate, 4),
        'warmup_margin_pct': rnd(m_t, 2),
        'uniformity_margin_pct': rnd(m_u, 2),
        'fluctuation_margin_pct': rnd(m_f, 2),
        'composite_risk_index': rnd(risk_index, 4),
        'measurement_uncertainty': rnd(u_meas, 4)
    }

    return {'outputs': outputs, 'steps': steps, 'status': status, 'triggered_threshold_index': idx}

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'setpoint_temp': 32, 'ambient_temp': 21, 'warmup_time': 20, 'temp_uniformity': 0.5, 'temp_fluctuation': 0.3, 'sensor_accuracy': 0.1, 'relative_humidity': 60, 'device_mode': 'incubator'}, {'setpoint_temp': '°C', 'ambient_temp': '°C', 'warmup_time': 'min', 'temp_uniformity': '°C', 'temp_fluctuation': '°C', 'sensor_accuracy': '°C', 'relative_humidity': '%'}), ensure_ascii=False, indent=2))
