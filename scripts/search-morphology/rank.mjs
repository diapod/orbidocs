// Offline S0/S1 harness. Run only on a trusted Material build.
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { runInNewContext } from "node:vm";

const [site, plans] = process.argv.slice(2);
const index = JSON.parse(readFileSync(join(site, "search/search_index.json"), "utf8"));
const workers = join(site, "assets/javascripts/workers");
const scripts = readdirSync(workers).filter(name => /^search\..+\.js$/.test(name));
assert.equal(scripts.length, 1);
const locations = new Set(index.docs.map(doc => doc.location));

// Same Material 9 worker protocol as check_published_search.mjs. Use the
// complete multilingual index so English results compete for the same slots.
let receive, response;
const worker = {
  console: { ...console, warn: message => { throw Error(message); } },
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
  assert.equal(response?.type, type + 1);
  return response.data;
}

await send(0, { ...index, options: { suggest: true } });
const cases = JSON.parse(readFileSync(plans, "utf8"));
const runs = [];
for (const { locale, section, location, queries } of cases) {
  const targets = location ? [location] : [...locations].filter(url =>
    url.startsWith(locale + "/doc/normative/") && url.endsWith("#" + section)
  );
  assert.equal(targets.length, 1, section);
  const [target] = targets;
  assert(locations.has(target) && target.startsWith(locale + "/") && target.includes("#"), target);
  const ranks = {};
  for (const [mode, query] of Object.entries(queries)) {
    const { items } = await send(2, query);
    // Material groups by article. Recover global section order by score.
    const results = items.flat().filter(hit => hit.score > 0 && hit.location.includes("#"));
    results.sort((a, b) => b.score - a.score);
    const rank = results.findIndex(hit => hit.location === target) + 1;
    ranks[mode] = rank || null;
  }
  runs.push(ranks);
}
const controls = {};
for (const term of ["P104-013", "nym/dh", "did:obx", "pseudonym-vault.v1", "X25519MLKEM768"]) {
  const { items } = await send(2, term);
  assert(items.length, term);
  controls[term] = items[0][0].location;
}
console.log(JSON.stringify({ runs, controls }));
