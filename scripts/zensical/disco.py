"""Measure the first page from the stock Disco worker in a local browser."""

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "search-morphology"))
from browser import rows, serve, sync_playwright


PROBE = """
async cases => {
  const config = JSON.parse(document.querySelector("#__config").textContent)
  const index = await (await fetch("/search.json")).json()
  const w = new Worker(config.search)
  function send(type, data) {
    return new Promise((resolve, reject) => {
      const timeout = setTimeout(() => reject(Error("Disco timeout")), 60000)
      w.onmessage = ({ data: reply }) => {
        clearTimeout(timeout)
        if (reply.type !== type + 1) reject(Error("Unexpected message " + reply.type))
        else resolve(reply.data)
      }
      w.onerror = e => reject(Error(e.message))
      w.postMessage({ type, data })
    })
  }
  const query = input => send(2, { input, filter: {
    input: {type:"operator", data:{operator:"and", operands:[]}},
    aggregation: {input:[{type:"term", data:{field:"tags"}}]}
  }})
  await send(0, index)
  const ranks = [], missing = []
  for (const row of cases) {
    const matches = index.items.filter(({location}) => row.location ?
      location === row.location.slice(3) :
      location.startsWith("doc/normative/") && location.endsWith("#" + row.section))
    if (matches.length > 1) throw Error("Ambiguous target " + row.query)
    if (!matches.length) missing.push(row.query)
    const result = await query(row.query)
    const locations = result.items.map(hit => index.items[hit.id].location)
    ranks.push(locations.indexOf(matches[0]?.location) + 1 || null)
  }
  w.terminate()
  return { worker: config.search, ranks, missing, first: ranks.filter(r => r === 1).length,
           top5: ranks.filter(r => r && r <= 5).length }
}
"""


def measure(root):
    cases = rows("queries.tsv") + rows("supplement.tsv")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        results = {"browser": browser.version}
        for lang in ("pl", "cs"):
            with serve(root / f"{lang}-standard/site") as url:
                page = browser.new_page()
                page.route("**/*", lambda route: route.continue_()
                           if route.request.url.startswith(url) else route.abort())
                page.goto(url)
                sample = [row for row in cases if row["locale"] == lang]
                results[lang] = page.evaluate(PROBE, sample)
                page.close()
        browser.close()
        return results


if __name__ == "__main__":
    print(json.dumps(measure(Path(sys.argv[1]).resolve()), indent=2, ensure_ascii=False))
