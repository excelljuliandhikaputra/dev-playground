// A small server on your own computer, for the lesson and the exercises. You don't have to change it.
// Server kecil di komputermu sendiri, untuk materi dan latihan. Tidak perlu kamu ubah.
//
// Try it yourself / Coba sendiri:  node test_server.js     then open the address in your browser. Stop with Ctrl + C.
import { createServer } from "node:http";
import { pathToFileURL } from "node:url";

const STUDENTS = [
  { id: 1, name: "Ani", city: "Surabaya" },
  { id: 2, name: "Budi", city: "Malang" },
  { id: 3, name: "Citra", city: "Surabaya" },
];

/** Returns [status, data] for a request. A path that starts with /slow gives the same answer, one second later. */
function answer(method, path, query, body) {
  if (method === "GET" && path === "/api/students") {
    const city = query.get("city");
    return [200, STUDENTS.filter((student) => city === null || student.city === city)];
  }
  if (method === "GET" && path.startsWith("/api/students/")) {
    const student = STUDENTS.find((one) => String(one.id) === path.split("/").at(-1));
    return student ? [200, student] : [404, { errors: ["Not found."] }];
  }
  if (method === "POST" && path === "/api/risk") {
    let student;
    try {
      student = JSON.parse(body);
    } catch {
      return [400, { errors: ["Body must be JSON."] }];
    }
    const errors = ["study_hours", "attendance"].filter((key) => typeof student?.[key] !== "number").map((key) => `${key} is missing.`);
    if (errors.length > 0) return [400, { errors }];
    const risk = student.study_hours * 2 + student.attendance >= 90 ? 0.12 : 0.81;
    return [200, { risk, level: risk > 0.5 ? "high" : "low" }];
  }
  if (path === "/api/broken") return [500, { errors: ["Something went wrong."] }];
  return [404, { errors: ["Not found."] }];
}

/** Starts the server. Port 0 = any free port. Returns { base, stop }. */
export async function startServer(port = 0) {
  const server = createServer(async (request, response) => {
    let body = "";
    for await (const part of request) body += part;
    const url = new URL(request.url, "http://localhost");
    const slow = url.pathname.startsWith("/slow/");
    const [status, data] = answer(request.method, url.pathname.replace("/slow/", "/"), url.searchParams, body);
    setTimeout(() => {
      response.writeHead(status, { "Content-Type": "application/json" });
      response.end(JSON.stringify(data));
    }, slow ? 1000 : 0);
  });
  await new Promise((resolve, reject) => server.once("error", reject).listen(port, "127.0.0.1", resolve));
  return {
    base: `http://127.0.0.1:${server.address().port}`,
    stop() {
      server.close();
      server.closeAllConnections();
    },
  };
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  const { base } = await startServer(8001);
  console.log(`${base}/api/students\n${base}/api/students/2\n${base}/slow/api/students\nStop: Ctrl + C`);
}
