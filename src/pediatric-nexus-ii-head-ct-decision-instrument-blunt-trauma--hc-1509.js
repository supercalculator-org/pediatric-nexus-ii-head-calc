/* eslint-disable */
// Auto-exported from items_workspaces/HC-1509.json -> implementation.js_code
// Calculator HC-1509 | slug pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509 | https://www.supercalculator.top/calc/pediatric-nexus-ii-head-ct-decision-instrument-blunt-trauma--hc-1509
// Standard ref: REF-HC-08
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const g = (k, d) => {
    const v = inputs && inputs[k];
    if (v === undefined || v === null || v === '') return d;
    const n = Number(v);
    return Number.isFinite(n) ? n : d;
  };
  const steps = [];
  let stepNo = 0;
  const push = (key, formula, substituted, value, unit) => {
    stepNo += 1;
    steps.push({ step_no: stepNo, key, formula, substituted, value, unit });
  };

  const sf = g('skull_fracture', 0) ? 1 : 0;
  const ams = g('altered_mental_status', 0) ? 1 : 0;
  const loc = g('loc', 0) ? 1 : 0;
  const vom = g('vomiting', 0) ? 1 : 0;
  const ha = g('severe_headache', 0) ? 1 : 0;

  push('skull_fracture', 'skull_fracture (0/1)', `skull_fracture=${sf}`, sf, 'points');
  push('altered_mental_status', 'altered_mental_status (0/1)', `ams=${ams}`, ams, 'points');
  push('loc', 'loc (0/1)', `loc=${loc}`, loc, 'points');
  push('vomiting', 'vomiting (0/1)', `vomiting=${vom}`, vom, 'points');
  push('severe_headache', 'severe_headache (0/1)', `headache=${ha}`, ha, 'points');

  const score = sf + ams + loc + vom + ha;
  push('nexus_score', 'score = sf + ams + loc + vom + ha', `${sf}+${ams}+${loc}+${vom}+${ha}`, score, 'points');

  let category, status, idx;
  if (score === 0) { category = 0; status = 'safe'; idx = 0; }
  else if (score === 1) { category = 1; status = 'warning'; idx = 1; }
  else { category = 2; status = 'critical'; idx = 2; }
  push('risk_category', 'category = f(score)', `score=${score} -> cat=${category}`, category, 'category');

  return {
    outputs: { nexus_score: score, risk_category: category },
    steps,
    status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
