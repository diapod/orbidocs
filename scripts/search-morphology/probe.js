// Playwright evaluates this function on the local site, using two real workers.
// Setup includes cloning the same parsed index. Queries include response transfer.
async ({ workers, cases }) => {
  const index = await (await fetch("/search/search_index.json")).json()
  const locations = index.docs.map(d => d.location)
  const targets = cases.map(row => {
    const matches = locations.filter(url => row.location ? url === row.location :
      url.startsWith(row.locale + "/doc/normative/") && url.endsWith("#" + row.section))
    if (matches.length !== 1) throw Error("Ambiguous target " + row.query)
    return matches[0]
  })
  async function send(worker, type, data) {
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(Error("Worker timeout")), 60000)
      worker.onmessage = ({ data: reply }) => {
        clearTimeout(timer)
        if (reply.type !== type + 1) reject(Error("Unexpected message"))
        else resolve(reply.data)
      }
      worker.onerror = event => reject(Error(event.message))
      worker.postMessage({ type, data })
    })
  }
  const scores = []
  const engines = []
  for (const url of workers) {
    const start = performance.now()
    const worker = new Worker(url)
    await send(worker, 0, { ...index, options: { suggest: true } })
    scores.push({ url, setupMs: performance.now() - start, ranks: [], times: [], prefixes: [] })
    engines.push(worker)
  }
  // Alternate which engine runs first. Exclude one warm-up per worker.
  for (const engine of engines) await send(engine, 2, cases[0].query)
  for (let i = 0; i < cases.length; ++i) {
    for (const j of i % 2 ? [1, 0] : [0, 1]) {
      const start = performance.now()
      const { items } = await send(engines[j], 2, cases[i].query)
      scores[j].times.push(performance.now() - start)
      const hits = items.flat().filter(hit => hit.score > 0 && hit.location.includes("#"))
      hits.sort((a, b) => b.score - a.score)
      scores[j].ranks.push(hits.findIndex(hit => hit.location === targets[i]) + 1 || null)
      if (j === 1) {
        const rank = scores[j].ranks[i]
        if (!rank || rank > 5) throw Error("Lost top-five section for " + cases[i].query)
        const nfd = cases[i].query.normalize("NFD")
        if (nfd !== cases[i].query) {
          const other = await send(engines[j], 2, nfd)
          if (JSON.stringify(items) !== JSON.stringify(other.items))
            throw Error("Decomposed query changed results for " + cases[i].query)
        }
      }
    }
  }
  // Time the whole worker reply for incomplete words, including result transfer.
  const prefixes = cases[0].locale === "pl" ?
    ["suwerenność uż", "suwerenność int"] : ["suverenita už", "suverenita int"]
  for (const prefix of prefixes) {
    const times = [[], []]
    let expected
    for (let i = 0; i < 10; ++i) {
      for (const j of i % 2 ? [1, 0] : [0, 1]) {
        const start = performance.now()
        const { suggest } = await send(engines[j], 2, prefix)
        times[j].push(performance.now() - start)
        if (i === 0 && j === 0) expected = suggest
        if (!expected?.length || JSON.stringify(expected) !== JSON.stringify(suggest))
          throw Error("Title suggestion changed for " + prefix)
      }
    }
    scores.forEach((score, j) => {
      times[j].sort((a, b) => a - b)
      score.prefixes.push({ prefix, suggest: expected, medianMs: (times[j][4] + times[j][5]) / 2 })
    })
  }
  for (const query of ['"Tania inteligencja"', '"Levná inteligence"', 'P104-013',
                       'nym/dh', 'did:obx', 'pseudonym-vault.v1', 'X25519MLKEM768']) {
    const [before, after] = await Promise.all(engines.map(w => send(w, 2, query)))
    if (!before.items.length || JSON.stringify(before) !== JSON.stringify(after))
      throw Error("Passthrough changed for " + query)
  }
  for (const engine of engines) engine.terminate()
  for (const score of scores) {
    const sorted = score.times.toSorted((a, b) => a - b)
    const mid = Math.floor(sorted.length / 2)
    score.medianMs = (sorted[mid] + sorted[Math.floor((sorted.length - 1) / 2)]) / 2
    score.p95Ms = sorted[Math.ceil(sorted.length * 0.95) - 1]
    score.first = score.ranks.filter(r => r === 1).length
    score.top5 = score.ranks.filter(r => r && r <= 5).length
  }
  return scores
}
