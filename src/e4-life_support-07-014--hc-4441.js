/* eslint-disable */
// Auto-exported from items_workspaces/HC-4441.json -> implementation.js_code
// Calculator HC-4441 | slug e4-life_support-07-014--hc-4441 | https://www.supercalculator.top/calc/e4-life_support-07-014--hc-4441
// Standard ref: EXT4-IEC60601-2-19
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};
  const num = (v, d) => (typeof v === 'number' && isFinite(v)) ? v : d;
  const rnd = (v, d) => { const p = Math.pow(10, d); return Math.round(v * p) / p; };
  const absTemp = (v, unit) => {
    if (unit === '°F' || unit === 'F') return (v - 32) * 5 / 9;
    if (unit === 'K') return v - 273.15;
    return v;
  };
  const deltaTemp = (v, unit) => {
    if (unit === '°F' || unit === 'F') return v * 5 / 9;
    return v;
  };
  const toMin = (v, unit) => {
    if (unit === 's') return v / 60;
    if (unit === 'h') return v * 60;
    return v;
  };
  const steps = [];
  const push = (key, formula, substituted, value, unit) => {
    steps.push({ step_no: steps.length + 1, key, formula, substituted, value, unit });
  };

  const setpointC = absTemp(num(inp.setpoint_temp, 32), u.setpoint_temp || '°C');
  const ambientC = absTemp(num(inp.ambient_temp, 21), u.ambient_temp || '°C');
  const warmupMin = toMin(num(inp.warmup_time, 20), u.warmup_time || 'min');
  const uniformityC = deltaTemp(num(inp.temp_uniformity, 0.5), u.temp_uniformity || '°C');
  const fluctuationC = deltaTemp(num(inp.temp_fluctuation, 0.3), u.temp_fluctuation || '°C');
  const accuracyC = deltaTemp(num(inp.sensor_accuracy, 0.1), u.sensor_accuracy || '°C');
  const rh = num(inp.relative_humidity, 60);
  const mode = inp.device_mode || 'incubator';

  push('setpoint_temp', 'T_set = f(v, unit)', num(inp.setpoint_temp, 32) + ' ' + (u.setpoint_temp || '°C') + ' -> ' + rnd(setpointC, 3) + ' °C', rnd(setpointC, 3), '°C');
  push('ambient_temp', 'T_amb = f(v, unit)', num(inp.ambient_temp, 21) + ' ' + (u.ambient_temp || '°C') + ' -> ' + rnd(ambientC, 3) + ' °C', rnd(ambientC, 3), '°C');
  push('warmup_time', 't_warm = f(v, unit)', num(inp.warmup_time, 20) + ' ' + (u.warmup_time || 'min') + ' -> ' + rnd(warmupMin, 3) + ' min', rnd(warmupMin, 3), 'min');
  push('temp_uniformity', 'U = f(v, unit)', num(inp.temp_uniformity, 0.5) + ' ' + (u.temp_uniformity || '°C') + ' -> ' + rnd(uniformityC, 3) + ' °C', rnd(uniformityC, 3), '°C');
  push('temp_fluctuation', 'F = f(v, unit)', num(inp.temp_fluctuation, 0.3) + ' ' + (u.temp_fluctuation || '°C') + ' -> ' + rnd(fluctuationC, 3) + ' °C', rnd(fluctuationC, 3), '°C');
  push('sensor_accuracy', 'a = f(v, unit)', num(inp.sensor_accuracy, 0.1) + ' ' + (u.sensor_accuracy || '°C') + ' -> ' + rnd(accuracyC, 3) + ' °C', rnd(accuracyC, 3), '°C');
  push('relative_humidity', 'RH = 环境相对湿度', String(rh) + ' %', rh, '%');
  push('device_mode', 'mode = 设备类型', String(mode), 0, '');

  let deltaT = setpointC - ambientC;
  let deltaTValid = true;
  if (deltaT <= 0.5) { deltaT = 0.5; deltaTValid = false; }
  push('delta_t', 'ΔT = T_set − T_amb', rnd(setpointC, 2) + ' − ' + rnd(ambientC, 2) + ' = ' + rnd(deltaT, 3), rnd(deltaT, 3), '°C');

  let rate = 0;
  if (warmupMin > 0) rate = deltaT / warmupMin;
  push('warmup_rate', 'k = ΔT / t_warm', rnd(deltaT, 3) + ' / ' + rnd(warmupMin, 3) + ' = ' + rnd(rate, 4), rnd(rate, 4), '°C/min');

  const DT_REF = 11.0;
  let tNorm = 999;
  if (rate > 1e-9) tNorm = DT_REF / rate;
  push('normalized_warmup_time', 't_norm = ΔT_ref / k', DT_REF + ' / ' + rnd(rate, 4) + ' = ' + rnd(tNorm, 3), rnd(tNorm, 3), 'min');

  const T_LIM = 30.0, U_LIM = 0.8, F_LIM = 0.5;
  push('limits', 'IEC 60601-2-19 限值', 'T_LIM=30 min, U_LIM=0.8 °C, F_LIM=0.5 °C', T_LIM, 'min');

  const rT = tNorm / T_LIM;
  const rU = uniformityC / U_LIM;
  const rF = fluctuationC / F_LIM;
  push('ratio_warmup', 'r_T = t_norm / T_LIM', rnd(tNorm, 3) + ' / ' + T_LIM + ' = ' + rnd(rT, 4), rnd(rT, 4), '');
  push('ratio_uniformity', 'r_U = U / U_LIM', rnd(uniformityC, 3) + ' / ' + U_LIM + ' = ' + rnd(rU, 4), rnd(rU, 4), '');
  push('ratio_fluctuation', 'r_F = F / F_LIM', rnd(fluctuationC, 3) + ' / ' + F_LIM + ' = ' + rnd(rF, 4), rnd(rF, 4), '');

  const riskIndex = Math.max(rT, rU, rF);
  push('composite_risk_index', 'R = max(r_T, r_U, r_F)', 'max(' + rnd(rT, 4) + ', ' + rnd(rU, 4) + ', ' + rnd(rF, 4) + ') = ' + rnd(riskIndex, 4), rnd(riskIndex, 4), '');

  let marginIndex = 100 * (1 - riskIndex);
  if (marginIndex < -100) marginIndex = -100;
  if (marginIndex > 100) marginIndex = 100;
  push('composite_margin_index', 'M = 100 × (1 − R)', '100 × (1 − ' + rnd(riskIndex, 4) + ') = ' + rnd(marginIndex, 2), rnd(marginIndex, 2), '%');

  const mT = (T_LIM - tNorm) / T_LIM * 100;
  const mU = (U_LIM - uniformityC) / U_LIM * 100;
  const mF = (F_LIM - fluctuationC) / F_LIM * 100;
  push('warmup_margin_pct', 'm_T = (T_LIM − t_norm)/T_LIM × 100', '(' + T_LIM + ' − ' + rnd(tNorm, 3) + ')/' + T_LIM + ' × 100 = ' + rnd(mT, 2), rnd(mT, 2), '%');
  push('uniformity_margin_pct', 'm_U = (U_LIM − U)/U_LIM × 100', '(' + U_LIM + ' − ' + rnd(uniformityC, 3) + ')/' + U_LIM + ' × 100 = ' + rnd(mU, 2), rnd(mU, 2), '%');
  push('fluctuation_margin_pct', 'm_F = (F_LIM − F)/F_LIM × 100', '(' + F_LIM + ' − ' + rnd(fluctuationC, 3) + ')/' + F_LIM + ' × 100 = ' + rnd(mF, 2), rnd(mF, 2), '%');

  const uMeas = Math.sqrt(accuracyC * accuracyC + 0.05 * 0.05);
  push('measurement_uncertainty', 'u = √(a² + 0.05²)', '√(' + rnd(accuracyC, 3) + '² + 0.05²) = ' + rnd(uMeas, 4), rnd(uMeas, 4), '°C');

  let status = 'safe';
  let idx = 0;
  if (riskIndex > 1.0) { status = 'critical'; idx = 2; }
  else if (riskIndex > 0.8) { status = 'warning'; idx = 1; }
  if (!deltaTValid) { status = 'critical'; idx = 2; }

  const outputs = {
    composite_margin_index: rnd(marginIndex, 2),
    normalized_warmup_time: rnd(tNorm, 3),
    warmup_rate: rnd(rate, 4),
    warmup_margin_pct: rnd(mT, 2),
    uniformity_margin_pct: rnd(mU, 2),
    fluctuation_margin_pct: rnd(mF, 2),
    composite_risk_index: rnd(riskIndex, 4),
    measurement_uncertainty: rnd(uMeas, 4)
  };

  return { outputs, steps, status, triggered_threshold_index: idx };
}

module.exports = { calculate };
