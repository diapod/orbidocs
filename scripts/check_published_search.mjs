// Exercise the built Material worker without reimplementing Lunr's query rules.
// Run only on a trusted local build, since this executes its JavaScript.
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { runInNewContext } from "node:vm";

const site = process.argv[2] ?? "output/html-i18n";
const workers = join(site, "assets/javascripts/workers");
const scripts = readdirSync(workers).filter(name => /^search\..+\.js$/.test(name));
assert.equal(scripts.length, 1, "Expected one Material search worker");
const index = JSON.parse(readFileSync(join(site, "search/search_index.json"), "utf8"));
const vision = "doc/normative/20-vision/VISION/";
const docs = index.docs.filter(doc => doc.location.includes(vision));

// Supply only the Web Worker message interface. Material 9 uses
// setup/ready (0/1) and query/result (2/3).
let receive, response;
const worker = {
  console,
  addEventListener(type, handler) {
    if (type === "message") receive = handler;
  },
  postMessage(message) { response = message; },
};
worker.self = worker;
runInNewContext(readFileSync(join(workers, scripts[0]), "utf8"), worker);

async function send(type, data) {
  response = undefined;
  await receive({ data: { type, data } });
  assert.equal(response?.type, type + 1, "Unexpected Material search response");
  return response.data;
}

await send(0, { config: index.config, docs, options: { suggest: true } });
const cases = [
  ["", "Sovereignty of intelligence and knowledge", "sovereignty-of-intelligence-and-knowledge"],
  ["pl/", "Suwerenność inteligencji i wiedzy", "suwerennosc-inteligencji-i-wiedzy"],
  ["cs/", "Suverenita inteligence a vědění", "suverenita-inteligence-a-vedeni"],
  ["pl/", "Tania inteligencja", "nierownowaga-wadzy"],
  ["cs/", "Levná inteligence", "nerovnovaha-moci"],
];
for (const [locale, phrase, section] of cases) {
  const query = '"' + phrase + '"';
  const expected = locale + vision + "#" + section;
  const { items } = await send(2, query);
  if (!items.flat().some(hit => hit.location === expected)) {
    console.error("Missing", expected, "for", query);
    process.exitCode = 1;
  }
}
if (!process.exitCode) console.log("Published search passed", cases.length, "queries");
