// Shows the web pages of this folder in your browser. You don't have to change it.
// Menampilkan halaman web di folder ini di browser. Tidak perlu kamu ubah.
//
//     node serve.js            then open the address that it prints. Stop with Ctrl + C.
//     node serve.js --python   the same, but /api/... is answered by your web app from Python 29 (port 8000)
//
// Only this computer can see it, and only files inside this folder.
import { createServer } from "node:http";
import { existsSync, readdirSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { extname, join, normalize, sep } from "node:path";
import { fileURLToPath } from "node:url";
import { answerApi } from "./05-risk-page/api.js";

const ROOT = fileURLToPath(new URL(".", import.meta.url));
const PORT = Number(process.argv.slice(2).find((word) => /^\d+$/.test(word)) ?? 8002);
const PYTHON = process.argv.includes("--python") ? "http://127.0.0.1:8000" : null;
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".svg": "image/svg+xml" };

/** Returns [status, JSON text] for an /api/ request: from api.js, or from the Python server. */
async function api(request, path) {
  let body = "";
  for await (const part of request) body += part;
  if (PYTHON === null) {
    const [status, data] = answerApi(request.method, path, body);
    return [status, JSON.stringify(data)];
  }
  try {
    const answer = await fetch(PYTHON + path, { method: request.method, body: request.method === "GET" ? undefined : body });
    return [answer.status, await answer.text()];
  } catch {
    return [502, JSON.stringify({ errors: ["The Python server isn't running. Start it with --serve."] })];
  }
}

const server = createServer(async (request, response) => {
  try {
    const path = decodeURIComponent(new URL(request.url, "http://localhost").pathname);
    if (path.startsWith("/api/")) {
      const [status, text] = await api(request, path);
      response.writeHead(status, { "Content-Type": "application/json; charset=utf-8" }).end(text);
      return;
    }
    const file = normalize(join(ROOT, path));
    const type = TYPES[extname(file)];
    if (!file.startsWith(ROOT.endsWith(sep) ? ROOT : ROOT + sep) || type === undefined) throw new Error("not allowed");
    const content = await readFile(file);
    response.writeHead(200, { "Content-Type": `${type}; charset=utf-8`, "Cache-Control": "no-store" }).end(content);
  } catch {
    response.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" }).end("Not found. / Tidak ditemukan.");
  }
});

server.on("error", (error) => {
  console.log(error.code === "EADDRINUSE" ? `Port ${PORT} is already used. Is serve.js running in another terminal? Or try: node serve.js ${PORT + 1}` : error.message);
  process.exitCode = 1;
});
server.listen(PORT, "127.0.0.1", () => {
  for (const folder of readdirSync(ROOT).sort()) {
    for (const page of ["lesson.html", "exercises.html", "index.html", "check.html"]) {
      if (existsSync(join(ROOT, folder, page))) console.log(`http://localhost:${PORT}/${folder}/${page}`);
    }
  }
  console.log("Stop: Ctrl + C");
});
