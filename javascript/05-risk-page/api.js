// The server side of this project, already finished: the same API as your web app in Python 29.
// Sisi server proyek ini, sudah jadi: API yang sama dengan web app-mu di Python 29.
//
//   POST /api/risk   { study_hours, sleep_hours, attendance, assignments_done }
//       200  { risk: 0.31, level: "medium" }
//       400  { errors: ["attendance must be between 0 and 100."] }
const LIMITS = { study_hours: [0, 80], sleep_hours: [2, 14], attendance: [0, 100], assignments_done: [0, 10] };

// A logistic regression, trained in Python on 400 made-up students (Python 22), saved as numbers.
const MODEL = {
  mean: { study_hours: 10.74, sleep_hours: 6.65, attendance: 81.91, assignments_done: 7.39 },
  std: { study_hours: 4.43, sleep_hours: 0.98, attendance: 11.5, assignments_done: 1.68 },
  weight: { study_hours: -2.04, sleep_hours: -0.76, attendance: -0.93, assignments_done: -0.57 },
  intercept: -0.82,
};

function check(data) {
  const errors = [];
  for (const [name, [min, max]] of Object.entries(LIMITS)) {
    const value = data[name];
    const isNumber = typeof value === "number" || (typeof value === "string" && value.trim() !== "" && !Number.isNaN(Number(value)));
    if (value === undefined) errors.push(`${name} is missing.`);
    else if (!isNumber) errors.push(`${name} must be a number.`);
    else if (!(Number(value) >= min && Number(value) <= max)) errors.push(`${name} must be between ${min} and ${max}.`);
  }
  return errors;
}

function predict(student) {
  let total = MODEL.intercept;
  for (const [name, weight] of Object.entries(MODEL.weight)) {
    total += ((Number(student[name]) - MODEL.mean[name]) / MODEL.std[name]) * weight;
  }
  return Math.round((1 / (1 + Math.exp(-total))) * 100) / 100;
}

/** Returns [status, data] for a request. */
export function answerApi(method, path, body) {
  if (path !== "/api/risk") return [404, { errors: ["Not found."] }];
  if (method !== "POST") return [405, { errors: ["Method not allowed."] }];
  let data;
  try {
    data = JSON.parse(body);
  } catch {
    return [400, { errors: ["Body must be JSON."] }];
  }
  if (typeof data !== "object" || data === null || Array.isArray(data)) return [400, { errors: ["Body must be a JSON object."] }];
  const errors = check(data);
  if (errors.length > 0) return [400, { errors }];
  const risk = predict(data);
  return [200, { risk, level: risk >= 0.6 ? "high" : risk >= 0.3 ? "medium" : "low" }];
}
