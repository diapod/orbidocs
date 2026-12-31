// Exercise the built Material workers without reimplementing Lunr's query rules.
// Run only on a trusted local build, since this executes its JavaScript.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { basename, dirname, join, normalize } from "node:path";
import { createContext, runInContext } from "node:vm";

const site = process.argv[2] ?? "output/html-i18n";
const read = path => readFileSync(join(site, path), "utf8");
const index = JSON.parse(read("search/search_index.json"));
const vision = "doc/normative/20-vision/VISION/";
const values = "doc/normative/30-core-values/CORE-VALUES/";
const docs = index.docs.filter(doc => doc.location.includes(vision) || doc.location.includes(values));

function configuredWorker(page) {
  const match = read(page).match(/<script id="__config"[^>]*>(.*?)<\/script>/s);
  const path = normalize(join(dirname(page), JSON.parse(match[1]).search));
  assert.equal(dirname(path), "assets/javascripts/workers");
  return path;
}

// Material 9 uses setup/ready (0/1) and query/result (2/3). Deliver one
// structured message to all listeners in registration order, as in a worker.
async function start(path) {
  const listeners = [];
  let response;
  const worker = createContext({
    console: { ...console, warn: message => { throw Error(message); } },
    addEventListener(type, handler) {
      if (type === "message") listeners.push(handler);
    },
    postMessage(message) { response = message; },
    importScripts(url) {
      assert.equal(url, "./" + basename(stock));
      runInContext(read(stock), worker);
    },
  });
  worker.self = worker;
  runInContext(read(path), worker);

  async function send(type, data) {
    response = undefined;
    const event = { data: { type, data } };
    for (const receive of listeners) await receive(event);
    assert.equal(response?.type, type + 1, "Unexpected Material search response");
    return { result: response.data, query: event.data.data };
  }
  await send(0, structuredClone({ config: index.config, docs, options: { suggest: true } }));
  return query => send(2, query);
}

const stock = configuredWorker("index.html");
assert.match(basename(stock), /^search\..+\.js$/);
const english = await start(stock);
// Keep the frozen S0/S1 experiment runnable on the pre-integration site.
const stockOnly = process.argv[3] === "--stock";
const engines = { "": english, "pl/": english, "cs/": english };
if (!stockOnly) {
  const folder = "search/inflection/";
  const manifest = JSON.parse(read(folder + "manifest.json"));
  for (const [file, digest] of Object.entries(manifest.sha256)) {
    assert.equal(createHash("sha256").update(read(folder + file)).digest("hex"), digest, file);
  }
}
for (const [locale, query, section] of [
  ["pl", "użytkownicy dane", "suwerennosc-uzytkownika-i-jego-danych"],
  ["cs", "uživatelé data", "suverenita-uzivatele-a-jeho-dat"],
]) {
  if (stockOnly) break;
  const path = configuredWorker(locale + "/index.html");
  assert(basename(path).startsWith("inflection." + locale + "."));
  assert.equal(configuredWorker(locale + "/" + vision + "index.html"), path);
  const engine = await start(path);
  engines[locale + "/"] = engine;
  const target = locale + "/" + values + "#" + section;
  const found = reply => reply.result.items.flat().find(hit => hit.location === target && hit.score);
  const reply = await engine(query);
  assert.notEqual(reply.query, query);
  const hit = found(reply);
  assert(hit, target);
  assert(Object.values(hit.terms).every(Boolean), "Synthetic terms marked missing");
  assert.equal((await english(query)).query, query);
  const titleCase = query[0].toUpperCase() + query.slice(1);
  assert(found(await engine(titleCase)));
  assert.equal((await engine(query.toUpperCase())).query, query.toUpperCase());
  for (const raw of ["P104-013", "nym/dh", "did:obx", "pseudonym-vault.v1", "X25519MLKEM768",
                     "API", "+required -exclude", "title:term", "word*", '"' + query + '"',
                     query.repeat(30)]) {
    const actual = await engine(raw);
    assert.equal(actual.query, raw);
    assert.equal(JSON.stringify(actual.result), JSON.stringify((await english(raw)).result));
  }
}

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
  const { result, query: actual } = await engines[locale](query);
  assert.equal(actual, query);
  assert(result.items.flat().some(hit => hit.location === expected), expected);
}
console.log(stockOnly ? "Stock search passed quoted phrases" :
  "Published search passed EN/PL/CS, quoted phrases, inflections and passthrough");
