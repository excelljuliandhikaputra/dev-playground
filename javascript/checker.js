// Shared checker for all JavaScript topics - do not edit.
// Checker bersama untuk semua topik JavaScript - jangan diubah.

/** Marks an expected error: the function must throw an Error whose message contains this text. */
export function throws(text) {
  return { throwsText: text };
}

/** Checks something about the result: step(result) must give the expected value. */
export function using(description, step, value) {
  return { description, step, value };
}

const LIMIT = 5000;

/** Waits for a promise, but not forever. */
async function settle(promise) {
  let timer;
  const late = new Promise((resolve, reject) => {
    timer = setTimeout(() => reject(new Error("still not finished after 5 seconds. Does every promise get its resolve?")), LIMIT);
  });
  try {
    return await Promise.race([promise, late]);
  } finally {
    clearTimeout(timer);
  }
}

const isElement = (value) => typeof Element !== "undefined" && value instanceof Element;

function show(value) {
  if (isElement(value)) return `<${value.localName}>`;
  if (typeof value === "function") return "a function";
  if (typeof value === "number" || value === undefined) return String(value);
  if (value instanceof Error) return `${value.name}: ${value.message}`;
  const text = JSON.stringify(value, (key, item) => (item === undefined ? "(undefined)" : typeof item === "number" && !Number.isFinite(item) ? String(item) : item));
  return text.length > 90 ? text.slice(0, 87) + "..." : text;
}

function kind(value) {
  if (value === null) return "null";
  return Array.isArray(value) ? "array" : typeof value;
}

/** Returns null if got is the same as expected, otherwise a short explanation. */
function difference(expected, got) {
  if (got === undefined && expected !== undefined) return "your function returned undefined (did you forget `return`?)";
  if (got instanceof Promise) return "this is still a Promise: an `await` is missing";
  if (kind(expected) !== kind(got)) return `expected ${show(expected)} (${kind(expected)}), got ${show(got)} (${kind(got)})`;
  if (kind(expected) === "array") {
    if (expected.length !== got.length) return `length: expected ${expected.length}, got ${got.length}`;
    for (let i = 0; i < expected.length; i++) {
      const problem = difference(expected[i], got[i]);
      if (problem) return `position ${i}: ${problem}`;
    }
    return null;
  }
  if (kind(expected) === "object") {
    const want = Object.keys(expected).sort().join(", ");
    const have = Object.keys(got).sort().join(", ");
    if (want !== have) return `keys: expected ${want || "(none)"}, got ${have || "(none)"}`;
    for (const key of Object.keys(expected)) {
      const problem = difference(expected[key], got[key]);
      if (problem) return `key ${key}: ${problem}`;
    }
    return null;
  }
  if (typeof expected === "number" && Math.abs(expected - got) < 1e-9) return null;
  return Object.is(expected, got) || expected === got ? null : `expected ${show(expected)}, got ${show(got)}`;
}

function source(func) {
  return func.toString().replace(/\/\*[\s\S]*?\*\/|\/\/.*$/gm, "");
}

function isTodo(func) {
  return /\{\s*\}\s*$/.test(source(func));
}

/** Where it crashed: the first step of the stack that has a line number and isn't part of a checker or of Node. */
function place(error) {
  const steps = String(error?.stack).split("\n").filter((step) => !/checker\.js|node:/.test(step));
  const line = steps.map((step) => step.match(/^\s*at .*:(\d+):\d+\)?$/)?.[1]).find(Boolean);
  return line ? ` (line ${line})` : "";
}

async function firstProblem(func, cases) {
  for (const [args, wanted] of cases) {
    const label = `${func.name}(${args.map(show).join(", ")})${wanted?.step ? `, ${wanted.description}` : ""}`;
    const expected = wanted?.step ? wanted.value : wanted;
    const before = show(args.map((arg) => (typeof arg === "function" ? null : arg)));
    try {
      let got = await settle(func(...args));
      if (wanted?.step) got = await settle(wanted.step(got));
      if (expected?.throwsText !== undefined) return [label, `expected an Error with "${expected.throwsText}", but got ${show(got)}`];
      const problem = difference(expected, got);
      if (problem) return [label, problem];
    } catch (error) {
      if (expected?.throwsText === undefined) return [label, `crashed: ${show(error)}${place(error)}`];
      if (!(error instanceof Error)) return [label, "throw an Error object: throw new Error(...)"];
      if (!error.message.includes(expected.throwsText)) return [label, `the message should contain "${expected.throwsText}", got "${error.message}"`];
    }
    if (show(args.map((arg) => (typeof arg === "function" ? null : arg))) !== before) return [label, "your function CHANGED the data it received. Make a new array or object."];
  }
  return null;
}

// An endless loop blocks this thread completely. So a second thread waits for a sign of life, and if there is none for
// 5 seconds, it asks the debugger for the line, prints the problem, and ends the program.
// Loop tanpa akhir memblokir thread ini. Jadi thread kedua menunggu tanda kehidupan, dan kalau 5 detik tidak ada, ia
// menanyakan barisnya ke debugger, mencetak masalahnya, lalu mengakhiri program.
const WATCHER = `
const { parentPort } = require("node:worker_threads");
const { Session } = require("node:inspector");
const files = new Map();
let silent = 0, now = null;
parentPort.on("message", (message) => { silent = 0; now = message ?? now; });
function stop(line) {
  const score = now.total ? "=".repeat(52) + "\\n  Score: " + now.score + " / " + now.total + "\\n" + "=".repeat(52) + "\\n" : "";
  require("node:fs").writeSync(1, "[FAIL] " + now.name + "\\n         problem: it took too long and was stopped" + line + ". Does a loop never end, or is there a shorter way?"
    + "\\n                  terlalu lama, jadi dihentikan. Apakah loop-nya tidak pernah selesai, atau ada cara yang lebih singkat?"
    + "\\n         The exercises after this one were not checked. / Soal setelah ini belum diperiksa.\\n" + score);
  process.kill(process.pid, "SIGKILL");
}
const timer = setInterval(() => {
  silent += 1;
  if (silent < 20 || now === null) return;
  clearInterval(timer);
  setTimeout(stop, 1000, "");
  const session = new Session();
  session.connectToMainThread();
  session.on("Debugger.scriptParsed", ({ params }) => files.set(params.scriptId, params.url));
  session.on("Debugger.paused", ({ params }) => {
    const step = params.callFrames.find(({ location }) => !/checker\\.js$|^node:|^$/.test(files.get(location.scriptId) ?? ""));
    stop(step ? " (line " + (step.location.lineNumber + 1) + ")" : "");
  });
  session.post("Debugger.enable");
  session.post("Debugger.pause");
}, 250);`;

/** Starts the second thread. Returns { exercise(message), stop() }. Does nothing on a page or while you debug. */
async function watch() {
  const nothing = { exercise() {}, stop() {} };
  if (!globalThis.process?.versions?.node) return nothing;
  const { url } = await import("node:inspector");
  if (url() || process.env.VSCODE_INSPECTOR_OPTIONS) return nothing;
  const { Worker } = await import("node:worker_threads");
  const worker = new Worker(WATCHER, { eval: true });
  worker.unref();
  const timer = setInterval(() => worker.postMessage(null), 500);
  return {
    async exercise(message) {
      await new Promise((resolve) => process.stdout.write("", resolve));
      worker.postMessage(message);
    },
    stop() {
      clearInterval(timer);
      return worker.terminate();
    },
  };
}

// In the terminal the report is printed, on a page it goes into the element with id="report".
function printLine(line) {
  const report = globalThis.document?.querySelector("#report");
  if (report) report.append(`${line}\n`);
  else console.log(line);
}

/**
 * exercises: a list of [function, cases, rules]. A case is [arguments, expected].
 * rules: { use: ["map"], avoid: ["for"] }
 */
export async function check(title, exercises, print = printLine) {
  print("=".repeat(52) + `\n  ${title}\n` + "=".repeat(52));
  let score = 0;
  const watcher = exercises.every(([func]) => isTodo(func)) ? null : await watch();
  for (const [index, [func, cases, rules = {}]] of exercises.entries()) {
    const name = `${String(index + 1).padStart(2)}. ${func.name}`;
    if (isTodo(func)) {
      print(`[TODO] ${name}`);
      continue;
    }
    await watcher?.exercise({ name, score, total: title ? exercises.length : 0 });
    const problem = await firstProblem(func, cases);
    const words = new Set(source(func).match(/[A-Za-z_$][\w$]*|=>|===?|\?\?|\?\.|\.\.\.|`/g));
    const bad = (rules.avoid ?? []).find((word) => words.has(word));
    const missing = (rules.use ?? []).find((word) => !words.has(word));
    if (problem) {
      print(`[FAIL] ${name}\n         check:   ${problem[0]}\n         problem: ${problem[1]}`);
    } else if (bad) {
      print(`[RULE] ${name} - correct, but don't use \`${bad}\` here`);
    } else if (missing) {
      print(`[RULE] ${name} - correct, but you must use \`${missing}\` here`);
    } else {
      print(`[PASS] ${name}`);
      score += 1;
    }
  }
  await watcher?.stop();
  print("=".repeat(52) + `\n  Score: ${score} / ${exercises.length}\n` + "=".repeat(52));
  return score;
}
