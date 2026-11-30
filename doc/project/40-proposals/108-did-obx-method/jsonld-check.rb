# P108-001: JSON-LD 1.1 checks of did:obx DID documents with the Ruby
# json-ld gem, an implementation independent of jsonld.js.
#
# Usage, after `gem install json-ld -v 3.3.2` (a separate GEM_HOME is fine):
#   ruby jsonld-check.rb VECTORS_JSON DID_CONTEXT OBX_CONTEXT OUT_DIR
# Run jsonld-check.mjs first with the same OUT_DIR: this script compares
# its N-Quads with that output. No network: the document loader serves the
# two local contexts and refuses every other URL.
require 'digest'
require 'json'
require 'json/ld'
require 'rdf/nquads'

vectors_path, did_ctx_path, obx_ctx_path, out_dir = ARGV
[did_ctx_path, obx_ctx_path].each do |f|
  puts "context #{File.basename(f)} sha256 #{Digest::SHA256.file(f).hexdigest}"
end
DID_URL = 'https://www.w3.org/ns/did/v1.1'
OBX_URL = 'https://docs.orbiplex.ai/ns/did-obx/v1'
OBX = 'https://docs.orbiplex.ai/ns/did-obx#'
SEC = 'https://w3id.org/security#'
LOCAL = { DID_URL => File.read(did_ctx_path), OBX_URL => File.read(obx_ctx_path) }
REQUESTED = []
LOADER = lambda do |url, **_options, &block|
  REQUESTED << url.to_s
  unless LOCAL.key?(url.to_s)
    raise JSON::LD::JsonLdError::LoadingDocumentFailed, "network access refused: #{url}"
  end
  remote = JSON::LD::API::RemoteDocument.new(LOCAL[url.to_s], documentUrl: url.to_s,
                                             contentType: 'application/ld+json')
  block ? block.call(remote) : remote
end
OPTS = { documentLoader: LOADER }

RESULTS = []
def check(name, ok, detail = '')
  RESULTS << ok
  puts "#{ok ? 'PASS' : 'FAIL'} #{name}#{detail.to_s.empty? ? '' : " – #{detail}"}"
end

def sort_keys(v)
  case v
  when Array then v.map { |x| sort_keys(x) }
  when Hash then v.keys.sort.to_h { |k| [k, sort_keys(v[k])] }
  else v
  end
end

def jcs(v) = JSON.generate(sort_keys(v))

vectors = JSON.parse(File.read(vectors_path))
vectors['positive'].each do |vec|
  doc = vec['did-document']
  did = vec['did']
  vm = "#{did}#key"
  tag = vec['name']

  # 1. Expansion; every input member must survive.
  expanded = JSON::LD::API.expand(doc, **OPTS)
  check("#{tag}: expand", expanded.length == 1)
  node = expanded.first
  check("#{tag}: subject id", node['@id'] == did)
  check("#{tag}: no member dropped", node.keys.length == doc.keys.length - 1,
        node.keys.length.to_s)
  vms = node[SEC + 'verificationMethod'] || []
  check("#{tag}: one verification method", vms.length == 1 && vms[0]['@id'] == vm)
  m = vms[0]
  check("#{tag}: no method member dropped", m.keys.length == 4, m.keys.length.to_s)
  check("#{tag}: type IRI", m['@type'] == [OBX + 'OrbiplexKeyDescriptor'])
  check("#{tag}: controller IRI", m[SEC + 'controller'] == [{ '@id' => did }])
  kd = m[OBX + 'keyDescriptor'] || []
  check("#{tag}: keyDescriptor is a JSON literal", kd.length == 1 && kd[0]['@type'] == '@json')
  check("#{tag}: JSON literal equals the descriptor",
        sort_keys(kd[0]['@value']) == sort_keys(vec['descriptor']))
  { 'authentication' => 'authenticationMethod', 'assertionMethod' => 'assertionMethod',
    'capabilityInvocation' => 'capabilityInvocationMethod',
    'capabilityDelegation' => 'capabilityDelegationMethod' }.each do |term, iri|
    check("#{tag}: #{term} -> sec:#{iri}", node[SEC + iri] == [{ '@id' => vm }])
  end

  # 2. Compaction with the same contexts, then a round trip.
  compacted = JSON::LD::API.compact(expanded, doc['@context'], **OPTS)
  re_expanded = JSON::LD::API.expand(compacted, **OPTS)
  check("#{tag}: compact -> expand round trip is stable",
        sort_keys(re_expanded) == sort_keys(expanded))
  expect = doc.merge('verificationMethod' => doc['verificationMethod'][0])
  check("#{tag}: compaction differs only in the verificationMethod array form",
        sort_keys(compacted) == sort_keys(expect))

  # 3. RDF: the JSON literal uses JCS; the dataset matches jsonld.js.
  statements = []
  JSON::LD::API.toRdf(doc, **OPTS) { |st| statements << st }
  lit = statements.find { |st| st.predicate.to_s == OBX + 'keyDescriptor' }.object
  check("#{tag}: rdf:JSON literal is the JCS form of the descriptor",
        lit.datatype.to_s == 'http://www.w3.org/1999/02/22-rdf-syntax-ns#JSON' &&
        lit.value == jcs(vec['descriptor']))
  nq = statements.map { |st| RDF::NQuads::Writer.serialize(st).strip }.sort.join("\n") + "\n"
  File.write(File.join(out_dir, "#{tag}.rb.nq"), nq)
  js_nq = File.join(out_dir, "#{tag}.js.nq")
  check("#{tag}: N-Quads equal to jsonld.js", File.exist?(js_nq) && File.read(js_nq) == nq,
        "#{statements.length} statements")
end

# 4. Protected terms.
base = vectors['positive'][0]['did-document']
attempts = [
  ['top-level keyDescriptor is shadowed', 'shadowed',
   ->(d) { d.merge('@context' => d['@context'] + [{ 'keyDescriptor' => 'https://attacker.example/kd' }]) }],
  ['embedded keyDescriptor in the method is shadowed', 'shadowed',
   ->(d) { d.merge('verificationMethod' => [{ '@context' => { 'keyDescriptor' => 'https://attacker.example/kd' } }.merge(d['verificationMethod'][0])]) }],
  ['protected embedded keyDescriptor is refused', 'protected term redefinition',
   ->(d) { d.merge('verificationMethod' => [{ '@context' => { '@protected' => true, 'keyDescriptor' => 'https://attacker.example/kd' } }.merge(d['verificationMethod'][0])]) }],
  ['top-level OrbiplexKeyDescriptor is refused', 'protected term redefinition',
   ->(d) { d.merge('@context' => d['@context'] + [{ 'OrbiplexKeyDescriptor' => 'https://attacker.example/T' }]) }],
  ['top-level controller is refused', 'protected term redefinition',
   ->(d) { d.merge('@context' => d['@context'] + [{ 'controller' => 'https://attacker.example/c' }]) }],
]
attempts.each do |name, expected, mk|
  outcome = begin
    e = JSON::LD::API.expand(mk.call(base), **OPTS)
    m = e[0][SEC + 'verificationMethod'][0]
    kd = m[OBX + 'keyDescriptor']
    kd && kd[0]['@type'] == '@json' && !m.to_json.include?('attacker.example') ? 'shadowed' : 'changed'
  rescue JSON::LD::JsonLdError => err
    err.code
  end
  check("protected: #{name}", outcome == expected, outcome)
end

check('no network: only the two local contexts were requested',
      REQUESTED.uniq.all? { |u| LOCAL.key?(u) }, REQUESTED.uniq.join(', '))
failed = RESULTS.count(false)
puts "json-ld gem #{JSON::LD::VERSION}: #{RESULTS.length - failed}/#{RESULTS.length} passed"
exit(failed.zero? ? 0 : 1)
