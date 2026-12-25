// Shows the web pages of this folder in your browser. You don't have to change it.
// Menampilkan halaman web di folder ini di browser. Tidak perlu kamu ubah.
//
//     node serve.js        then open the address that it prints. Stop with Ctrl + C.
//
// Only this computer can see it, and only files inside this folder.
import { createServer } from "node:http";
import { existsSync, readdirSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { extname, join, normalize, sep } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = fileURLToPath(new URL(".", import.meta.url));
const PORT = Number(process.argv[2] ?? 8002);
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".svg": "image/svg+xml" };

const server = createServer(async (request, response) => {
  try {
    const path = decodeURIComponent(new URL(request.url, "http://localhost").pathname);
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
    for (const page of ["lesson.html", "exercises.html", "index.html"]) {
      if (existsSync(join(ROOT, folder, page))) console.log(`http://localhost:${PORT}/${folder}/${page}`);
    }
  }
  console.log("Stop: Ctrl + C");
});
