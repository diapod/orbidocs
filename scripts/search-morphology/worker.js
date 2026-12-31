// Loaded only in the PL or CS dedicated search worker, before Material 9.
// The UI, index, ranking and quoted/technical query syntax stay with Material.
function installInflections(groups) {
  const forms = new Map()
  for (const group of groups) {
    for (const term of group) {
      if (!forms.has(term)) forms.set(term, [])
      forms.get(term).push(group)
    }
  }

  function expand(query) {
    if (query.length > 256 || !/^\p{L}+(?:\s+\p{L}+)*$/u.test(query.trim())) return
    const terms = query.trim().split(/\s+/u)
    if (terms.length > 12 || terms.some(t => t.length > 1 && t === t.toUpperCase())) return
    const words = terms.map(t => t.toLowerCase())
    const added = new Set()
    const variants = new Map()
    for (const word of words) {
      // Follow direct groups only, even when a spelling belongs to several.
      const family = forms.get(word)
      if (!family) continue
      const matches = new Set()
      for (const group of family) {
        for (const form of group) {
          if (words.some(prefix => form.startsWith(prefix))) continue
          matches.add(form)
          added.add(form)
          if (added.size > 48) return
        }
      }
      variants.set(word, matches)
    }
    if (added.size) return { added, variants }
  }

  // Material handles one query per message and returns one result in order.
  // Keep the matched spellings for highlighting, hide synthetic missing terms.
  const pending = []
  self.addEventListener("message", ({ data: message }) => {
    if (message.type !== 2) return
    const plan = expand(message.data)
    pending.push(plan)
    if (plan) {
      // A unit boost prevents Material from adding a second prefix wildcard.
      message.data = [message.data.trim(), ...Array.from(plan.added).sort().map(v => v + "^1")].join(" ")
    }
  })
  const send = self.postMessage.bind(self)
  self.postMessage = (message, ...args) => {
    if (message.type === 3) {
      const plan = pending.shift()
      if (plan) {
        for (const group of message.data.items) {
          for (const { terms } of group) {
            for (const [term, matched] of Object.entries(terms)) {
              if (matched) continue
              if (plan.added.has(term) || [...(plan.variants.get(term) || [])].some(v => terms[v]))
                delete terms[term]
            }
          }
        }
      }
    }
    send(message, ...args)
  }
}
