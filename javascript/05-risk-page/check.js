// The checker of the project - do not edit. / Checker proyek ini - jangan diubah.
import { check, using } from "../checker.js";

const pause = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const texts = (list) => [...list.children].map((item) => item.textContent);

/** A new copy of the real page, so that every test starts clean. */
let markup;
async function newPage() {
  markup ??= new DOMParser().parseFromString(await (await fetch("index.html")).text(), "text/html").querySelector("main");
  const main = markup.cloneNode(true);
  document.querySelector("#stage").replaceChildren(main);
  return { form: main.querySelector("form"), button: main.querySelector("form button"), status: main.querySelector("#status"), result: main.querySelector("#result"), list: main.querySelector("#history") };
}

function memory(text = null) {
  const saved = { history: text };
  return { getItem: (key) => saved[key] ?? null, setItem: (key, value) => { saved[key] = String(value); } };
}

const ANI = { study_hours: 10, sleep_hours: 7, attendance: 85, assignments_done: 7 };
const FORM = { study_hours: "10", sleep_hours: " 7 ", attendance: "85", assignments_done: "7" };
const LINE = "study 10, sleep 7, attendance 85, assignments 7";
const submit = (form) => !form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
const invalid = (form) => ["study_hours", "sleep_hours", "attendance", "assignments_done"].map((name) => `${form.elements[name].getAttribute("aria-invalid")} ${form.querySelector(`#${name}-error`).textContent}`.trim());

/** Runs askRisk with another fetch, for the answers that a real server seldom gives. */
async function withFetch(replacement, action) {
  const original = window.fetch;
  window.fetch = replacement;
  try {
    return await action();
  } finally {
    window.fetch = original;
  }
}
const never = (url, options) => new Promise((resolve, reject) => {
  if (options?.signal) options.signal.addEventListener("abort", () => reject(options.signal.reason));
  else setTimeout(() => reject(new TypeError("no signal")), 500);
});

export async function run(app) {
  const { checkField, readStudent, compareRisk, addToHistory, loadHistory, askRisk, showErrors, drawResult, drawHistory, start } = app;
  const errorPage = await newPage();
  const resultPage = await newPage();
  const box = resultPage.result;
  const list = document.createElement("ol");
  list.innerHTML = "<li>old</li>";
  const look = () => [box.querySelector(".number").textContent, box.querySelector(".level").textContent, box.querySelector(".fill").style.width, box.classList.contains("high"), box.hidden];

  let page;
  let store;
  let asked = [];
  let answers = [];
  const ask = async (student) => {
    asked.push(student);
    await pause(20);
    return answers.shift();
  };
  const begin = async (text) => {
    page = await newPage();
    store = memory(text);
    asked = [];
    return start(page, ask, store);
  };

  await check("JavaScript 05 - A Page for Your Model", [
    [checkField, [[["study_hours", "10"], null], [["study_hours", ""], "Fill this in."], [["study_hours", "   "], "Fill this in."], [["sleep_hours", "seven"], "This must be a number."], [["study_hours", "81"], "Between 0 and 80."], [["study_hours", "80"], null], [["sleep_hours", "2"], null], [["sleep_hours", "1.9"], "Between 2 and 14."], [["attendance", "0"], null]]],
    [readStudent, [[[FORM], { student: ANI, errors: {} }], [[{ ...FORM, assignments_done: "", attendance: "101" }], { student: { study_hours: 10, sleep_hours: 7 }, errors: { attendance: "Between 0 and 100.", assignments_done: "Fill this in." } }]]],
    [compareRisk, [[[0.2, 0.32], "12 points lower than before"], [[0.81, 0.12], "69 points higher than before"], [[0.5, 0.5], "Same as before"], [[0.5, undefined], ""], [[0.05, 0], "5 points higher than before"], [[0.57, 0.28], "29 points higher than before"]]],
    [addToHistory, [[[[], 1], [1]], [[[1, 2, 3], 4], [4, 1, 2, 3]], [[[1, 2, 3, 4, 5], 6], [6, 1, 2, 3, 4]]]],
    [loadHistory, [[[memory()], []], [[memory('[{"risk":0.3}]')], [{ risk: 0.3 }]], [[memory("[{")], []], [[memory('{"a":1}')], []]]],
    [askRisk, [
      [[ANI], { ok: true, risk: 0.3, level: "medium" }],
      [[{ ...ANI, attendance: 101, sleep_hours: 1 }], { ok: false, message: "sleep_hours must be between 2 and 14. attendance must be between 0 and 100." }],
      [[ANI, 3000], using("if the server never answers, with ms = 50", () => withFetch(never, () => askRisk(ANI, 50)), { ok: false, message: "The server took too long." })],
      [[ANI, 3000], using("if the server is off", () => withFetch(() => Promise.reject(new TypeError("Failed to fetch")), () => askRisk(ANI, 50)), { ok: false, message: "The server can't be reached." })],
    ]],
    [showErrors, [
      [[errorPage.form, { attendance: "Between 0 and 100.", assignments_done: "Fill this in." }], using("aria-invalid and message of every field", () => invalid(errorPage.form), ["false", "false", "true Between 0 and 100.", "true Fill this in."])],
      [[errorPage.form, {}], using("with no errors afterwards", () => invalid(errorPage.form), ["false", "false", "false", "false"])],
      [[errorPage.form, {}], using("where the cursor is, with an error in sleep_hours and attendance", async () => { const { form } = await newPage(); showErrors(form, { attendance: "x", sleep_hours: "y" }); return document.activeElement.name; }, "sleep_hours")],
    ]],
    [drawResult, [[[box, 0.812, "high"], using("[number, level, width, class high, hidden]", look, ["81%", "high risk", "81%", true, false])], [[box, 0.29, "low"], using("[number, level, width, class high, hidden]", look, ["29%", "low risk", "29%", false, false])]]],
    [drawHistory, [[[list, [{ student: ANI, risk: 0.29 }, { student: { ...ANI, study_hours: 2 }, risk: 0.9 }]], using("the items", () => texts(list), [`29%: ${LINE}`, "90%: study 2, sleep 7, attendance 85, assignments 7"])], [[list, []], using("the items", () => texts(list), [])]]],
    [start, [
      [[await newPage(), ask, memory()], using("with a saved history: the list", async () => { await begin(JSON.stringify([{ student: ANI, risk: 0.4 }])); return texts(page.list); }, [`40%: ${LINE}`])],
      [[await newPage(), ask, memory()], using("a form with an error: [new page prevented, questions to the server, button disabled, sleep_hours]", async () => { await begin(); page.form.elements.sleep_hours.value = "x"; const prevented = submit(page.form); await pause(5); return [prevented, asked.length, page.button.disabled, invalid(page.form)[1]]; }, [true, 0, false, "true This must be a number."])],
      [[await newPage(), ask, memory()], using("while waiting: [disabled, status, question]", async () => { await begin(); answers = [{ ok: true, risk: 0.31, level: "medium" }]; submit(page.form); await pause(5); const now = [page.button.disabled, page.status.textContent, asked]; await pause(50); return now; }, [true, "Calculating...", [ANI]])],
      [[await newPage(), ask, memory()], using("after two answers: [disabled, status, number, list, saved]", async () => { await begin(); answers = [{ ok: true, risk: 0.31, level: "medium" }, { ok: true, risk: 0.2, level: "low" }]; submit(page.form); await pause(50); submit(page.form); await pause(50); return [page.button.disabled, page.status.textContent, page.result.querySelector(".number").textContent, texts(page.list), JSON.parse(store.getItem("history")).map((entry) => entry.risk)]; }, [false, "11 points lower than before", "20%", [`20%: ${LINE}`, `31%: ${LINE}`], [0.2, 0.31]])],
      [[await newPage(), ask, memory()], using("if the answer isn't ok: [disabled, status, result hidden, list]", async () => { await begin(); answers = [{ ok: false, message: "Try <b>again</b>." }]; submit(page.form); await pause(50); return [page.button.disabled, page.status.textContent, page.result.hidden, texts(page.list)]; }, [false, "Try <b>again</b>.", true, []])],
    ]],
  ]);
  document.querySelector("#stage").replaceChildren();
}
