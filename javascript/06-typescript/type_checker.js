// The checker of this topic - do not edit. / Checker topik ini - jangan diubah.
//
// Node.js runs TypeScript, but it doesn't check the types. VS Code brings its own copy of TypeScript, so this file
// borrows that one. You don't have to install anything.
// Node.js menjalankan TypeScript, tapi tidak memeriksa tipenya. VS Code membawa TypeScript-nya sendiri, jadi file ini
// meminjamnya. Kamu tidak perlu menginstal apa pun.
import { existsSync, readdirSync } from "node:fs";
import { createRequire } from "node:module";
import { basename, dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { check } from "../checker.js";

const INSIDE = "resources/app/extensions/node_modules/typescript/lib/typescript.js";

function findTypeScript() {
  const homes = [process.env.LOCALAPPDATA && join(process.env.LOCALAPPDATA, "Programs"), process.env.ProgramFiles];
  for (const home of homes.filter(Boolean)) {
    const app = join(home, "Microsoft VS Code");
    if (!existsSync(app)) continue;
    for (const folder of ["", ...readdirSync(app)]) {
      const file = join(app, folder, INSIDE);
      if (existsSync(file)) return createRequire(import.meta.url)(file);
    }
  }
  return null;
}

const OPTIONS = { strict: true, noEmit: true, target: "esnext", module: "nodenext", allowImportingTsExtensions: true, erasableSyntaxOnly: true, verbatimModuleSyntax: true, types: [] };

/** Reads the file, and extra pieces of code that exist only in memory, as TypeScript sees them. */
function analyze(ts, file, pieces) {
  const folder = dirname(file);
  const { options } = ts.convertCompilerOptionsFromJson(OPTIONS, folder);
  const host = ts.createCompilerHost(options);
  const memory = new Map(pieces.map((code, i) => [join(folder, `piece_${i}.ts`).replaceAll("\\", "/"), `import type * as my from "./${basename(file)}";\nimport * as code from "./${basename(file)}";\nexport {};\n${code}\n`]));
  const { fileExists, readFile, getSourceFile } = host;
  host.fileExists = (name) => memory.has(name) || fileExists.call(host, name);
  host.readFile = (name) => memory.get(name) ?? readFile.call(host, name);
  host.getSourceFile = (name, ...rest) => (memory.has(name) ? ts.createSourceFile(name, memory.get(name), ts.ScriptTarget.ESNext, true) : getSourceFile.call(host, name, ...rest));
  const program = ts.createProgram([file.replaceAll("\\", "/"), ...memory.keys()], options, host);
  const errorsOf = (name) => {
    const source = program.getSourceFile(name);
    return [...program.getSyntacticDiagnostics(source), ...program.getSemanticDiagnostics(source)].map((error) => ({ start: error.start, line: source.getLineAndCharacterOfPosition(error.start).line + 1, text: ts.flattenDiagnosticMessageText(error.messageText, " ") }));
  };
  return { source: program.getSourceFile(file.replaceAll("\\", "/")), own: errorsOf(file.replaceAll("\\", "/")), pieces: [...memory.keys()].map(errorsOf) };
}

/** `any` and `as` silence TypeScript instead of answering it. Returns the one that is used, or null. */
function shortcut(ts, node) {
  if (node.kind === ts.SyntaxKind.AnyKeyword) return "any";
  if (ts.isAsExpression(node) && node.type.getText() !== "const") return "as";
  return ts.forEachChild(node, (child) => shortcut(ts, child) ?? undefined) ?? null;
}

/** Finds the type or function with this name: { start, end, todo, shortcut }. */
function part(ts, source, name) {
  const node = source.statements.find((one) => (ts.isFunctionDeclaration(one) || ts.isTypeAliasDeclaration(one) || ts.isInterfaceDeclaration(one)) && one.name?.text === name);
  if (node === undefined) return null;
  const todo = ts.isFunctionDeclaration(node) ? node.body?.statements.length === 0 : ts.isTypeAliasDeclaration(node) && node.type.kind === ts.SyntaxKind.UnknownKeyword;
  return { start: node.getStart(source), end: node.end, todo, shortcut: shortcut(ts, node) };
}

/**
 * exercises: a list of { names, run, good, bad }.
 *   names  the types and functions of this exercise
 *   run    [function, cases] for the normal checker, or nothing if there are only types
 *   good   pieces of code that TypeScript must accept;  bad  pieces that it must refuse
 */
export async function checkTypes(title, url, exercises) {
  const file = fileURLToPath(url);
  const ts = findTypeScript();
  const line = "=".repeat(52);
  console.log(`${line}\n  ${title}\n${line}`);
  const pieces = exercises.flatMap(({ good = [], bad = [] }) => [...good, ...bad]);
  const seen = ts && analyze(ts, file, pieces);
  let next = 0;
  let score = 0;
  for (const [index, { names, run, good = [], bad = [] }] of exercises.entries()) {
    const label = `${String(index + 1).padStart(2)}. ${names.join(", ")}`;
    const results = seen ? seen.pieces.slice(next, next + good.length + bad.length) : [];
    next += good.length + bad.length;
    const parts = seen ? names.map((name) => part(ts, seen.source, name)) : [];
    const report = [];
    if (parts.length > 0 && parts.every((one) => one?.todo)) {
      console.log(`[TODO] ${label}`);
      continue;
    }
    const missing = names.find((name, i) => parts.length > 0 && parts[i] === null);
    const own = parts.flatMap((one) => (one ? seen.own.filter((error) => error.start >= one.start && error.start <= one.end) : []));
    const refused = results.slice(0, good.length).findIndex((errors) => errors.length > 0);
    const accepted = results.slice(good.length).findIndex((errors) => errors.length === 0);
    if (missing) report.push(`${missing} is gone. Don't rename it.`);
    else if (own.length > 0) report.push(`TypeScript, line ${own[0].line}: ${own[0].text}`);
    else if (refused >= 0) report.push(`this must be allowed:  ${good[refused]}`, `TypeScript: ${results[refused][0].text}`);
    else if (accepted >= 0) report.push(`TypeScript must refuse this, but your types allow it:`, bad[accepted]);
    if (report.length === 0 && run) {
      const lines = [];
      await check("", [run], (text) => lines.push(text));
      const result = lines.find((text) => /^\[(TODO|FAIL|RULE)/.test(text));
      if (result?.startsWith("[TODO]")) {
        console.log(`[TODO] ${label}`);
        continue;
      }
      if (result) report.push(...result.split("\n").slice(1).map((text) => text.trim()));
      if (result && report.length === 0) report.push(result);
    }
    const word = parts.map((one) => one?.shortcut).find(Boolean);
    if (report.length === 0 && word) {
      console.log(`[RULE] ${label} - correct, but don't use \`${word}\` here`);
    } else if (report.length > 0) {
      console.log(`[FAIL] ${label}\n${report.map((text) => `         ${text}`).join("\n")}`);
    } else {
      console.log(`[PASS] ${label}${ts ? "" : "  (types not checked)"}`);
      score += 1;
    }
  }
  console.log(`${line}\n  Score: ${score} / ${exercises.length}\n${line}`);
  if (!ts) console.log("TypeScript from VS Code was not found, so only the results were checked. Open this file in VS Code and look for red lines.\nTypeScript dari VS Code tidak ditemukan, jadi hanya hasilnya yang diperiksa. Buka file ini di VS Code dan cari garis merah.");
}
