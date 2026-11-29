// P108-001: JSON-LD 1.1 checks of did:obx DID documents with jsonld.js.
//
// Usage, from a scratch directory where `npm install jsonld@9.0.0` ran:
//   node jsonld-check.mjs VECTORS_JSON DID_CONTEXT OBX_CONTEXT OUT_DIR
// DID_CONTEXT is a local copy of the DID v1.1 context; on 2026-11-29 that
// was https://www.w3.org/ns/did-vocab/v1.1rc1.jsonld. OUT_DIR receives
// sorted N-Quads per vector for comparison with jsonld-check.rb.
// No network: the document loader serves the two local contexts and
// refuses every other URL.
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import jsonld from 'jsonld';

const [vectorsPath, didCtxPath, obxCtxPath, outDir] = process.argv.slice(2);
for (const f of [didCtxPath, obxCtxPath]) {
  const h = crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
  console.log(`context ${path.basename(f)} sha256 ${h}`);
}
const DID_URL = 'https://www.w3.org/ns/did/v1.1';
const OBX_URL = 'https://docs.orbiplex.ai/ns/did-obx/v1';
const OBX = 'https://docs.orbiplex.ai/ns/did-obx#';
const SEC = 'https://w3id.org/security#';
const local = {
  [DID_URL]: JSON.parse(fs.readFileSync(didCtxPath, 'utf8')),
  [OBX_URL]: JSON.parse(fs.readFileSync(obxCtxPath, 'utf8')),
};
const requested = new Set();
const documentLoader = async (url) => {
  requested.add(url);
  if (!(url in local)) throw new Error(`network access refused: ${url}`);
  return {contextUrl: null, documentUrl: url, document: local[url]};
};
const opts = {documentLoader, safe: true};

const vectors = JSON.parse(fs.readFileSync(vectorsPath, 'utf8'));
const results = [];
const check = (name, ok, detail = '') => {
  results.push({name, ok, detail});
  console.log(`${ok ? 'PASS' : 'FAIL'} ${name}${detail ? ' – ' + detail : ''}`);
};
const eq = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const sortKeys = (v) => Array.isArray(v) ? v.map(sortKeys)
  : v && typeof v === 'object'
    ? Object.fromEntries(Object.keys(v).sort().map(k => [k, sortKeys(v[k])]))
    : v;
const jcs = (v) => JSON.stringify(sortKeys(v));

for (const vec of vectors.positive) {
  const doc = vec['did-document'];
  const did = vec.did;
  const vm = `${did}#key`;
  const tag = vec.name;

  // 1. Expansion in safe mode: no term may be dropped.
  const expanded = await jsonld.expand(doc, opts);
  check(`${tag}: expand (safe mode)`, expanded.length === 1);
  const node = expanded[0];
  check(`${tag}: subject id`, node['@id'] === did);
  const vms = node[SEC + 'verificationMethod'] || [];
  check(`${tag}: one verification method`, vms.length === 1 && vms[0]['@id'] === vm);
  const m = vms[0];
  check(`${tag}: type IRI`, eq(m['@type'], [OBX + 'OrbiplexKeyDescriptor']));
  check(`${tag}: controller IRI`, eq(m[SEC + 'controller'], [{'@id': did}]));
  const kd = m[OBX + 'keyDescriptor'] || [];
  check(`${tag}: keyDescriptor is a JSON literal`,
        kd.length === 1 && kd[0]['@type'] === '@json');
  check(`${tag}: JSON literal equals the descriptor`,
        eq(sortKeys(kd[0]['@value']), sortKeys(vec.descriptor)));
  for (const [term, iri] of [['authentication', 'authenticationMethod'],
                             ['assertionMethod', 'assertionMethod'],
                             ['capabilityInvocation', 'capabilityInvocationMethod'],
                             ['capabilityDelegation', 'capabilityDelegationMethod']]) {
    check(`${tag}: ${term} -> sec:${iri}`, eq(node[SEC + iri], [{'@id': vm}]));
  }

  // 2. Compaction with the same contexts, then a round trip.
  const compacted = await jsonld.compact(expanded, doc['@context'], opts);
  const exact = eq(sortKeys(compacted), sortKeys(doc));
  const reExpanded = await jsonld.expand(compacted, opts);
  check(`${tag}: compact -> expand round trip is stable`,
        eq(sortKeys(reExpanded), sortKeys(expanded)));
  // The DID v1.1 context gives verificationMethod no @set container, so
  // compaction renders a single method as an object. Nothing else differs.
  const expectCompacted = {...doc, verificationMethod: doc.verificationMethod[0]};
  check(`${tag}: compaction differs only in the verificationMethod array form`,
        !exact && eq(sortKeys(compacted), sortKeys(expectCompacted)));

  // 3. RDF: the JSON literal uses JCS.
  const nquads = await jsonld.toRDF(doc, {...opts, format: 'application/n-quads'});
  const lit = nquads.split('\n').find(l => l.includes(OBX + 'keyDescriptor'));
  const lexical = JSON.parse(lit.slice(lit.indexOf('"'), lit.lastIndexOf('"^^') + 1));
  check(`${tag}: rdf:JSON literal is the JCS form of the descriptor`,
        lit.endsWith('<http://www.w3.org/1999/02/22-rdf-syntax-ns#JSON> .')
        && lexical === jcs(vec.descriptor));
  fs.writeFileSync(path.join(outDir, `${tag}.js.nq`), nquads.split('\n').filter(Boolean).sort().join('\n') + '\n');
}

// 4. Protected terms: redefinitions after our context must fail.
const base = vectors.positive[0]['did-document'];
const VMKEY = SEC + 'verificationMethod';
const attempts = [
  // keyDescriptor exists only in the type-scoped context, so a top-level or
  // unprotected embedded definition is shadowed inside the method node.
  ['top-level keyDescriptor is shadowed', 'shadowed',
   d => ({...d, '@context': [...d['@context'], {keyDescriptor: 'https://attacker.example/kd'}]})],
  ['embedded keyDescriptor in the method is shadowed', 'shadowed',
   d => ({...d, verificationMethod: [{'@context': {keyDescriptor: 'https://attacker.example/kd'}, ...d.verificationMethod[0]}]})],
  ['protected embedded keyDescriptor is refused', 'protected term redefinition',
   d => ({...d, verificationMethod: [{'@context': {'@protected': true, keyDescriptor: 'https://attacker.example/kd'}, ...d.verificationMethod[0]}]})],
  ['top-level OrbiplexKeyDescriptor is refused', 'protected term redefinition',
   d => ({...d, '@context': [...d['@context'], {OrbiplexKeyDescriptor: 'https://attacker.example/T'}]})],
  ['top-level controller is refused', 'protected term redefinition',
   d => ({...d, '@context': [...d['@context'], {controller: 'https://attacker.example/c'}]})],
];
for (const [name, expected, mk] of attempts) {
  let outcome;
  try {
    const e = await jsonld.expand(mk(base), {documentLoader});
    const m = e[0][VMKEY][0];
    const kd = m[OBX + 'keyDescriptor'];
    outcome = kd && kd[0]['@type'] === '@json' && !JSON.stringify(m).includes('attacker.example')
      ? 'shadowed' : 'changed';
  } catch (err) { outcome = err.details?.code || err.name; }
  check(`protected: ${name}`, outcome === expected, outcome);
}
// Without our context, safe mode refuses the undefined terms.
{
  const doc = {...base, '@context': DID_URL};
  let code = null;
  try { await jsonld.expand(doc, opts); } catch (e) { code = e.details?.event?.code || e.details?.code || e.name; }
  check('safe mode: document without the did:obx context is refused', code !== null, String(code));
}

check('no network: only the two local contexts were requested',
      [...requested].every(u => u in local), [...requested].join(', '));
const failed = results.filter(r => !r.ok).length;
console.log(`jsonld.js: ${results.length - failed}/${results.length} passed`);
process.exit(failed ? 1 : 0);
