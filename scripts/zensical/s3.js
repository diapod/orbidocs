// S3 only. Keep the Material bundle and the existing diagram renderer intact.
(() => {
  const labels = {
    en: ["Navigation", "Search", "Open larger", "Expanded diagram", "Zoom out", "Zoom in", "Reset", "Close"],
    pl: ["Nawigacja", "Szukaj", "Powiększ diagram", "Powiększony diagram", "Pomniejsz", "Powiększ", "Resetuj", "Zamknij"],
    cs: ["Navigace", "Hledat", "Zvětšit diagram", "Zvětšený diagram", "Oddálit", "Přiblížit", "Obnovit", "Zavřít"]
  }[document.documentElement.lang]

  for (const [i, id] of ["__drawer", "__search"].entries()) {
    const trigger = document.querySelector('.md-header label[for="' + id + '"]')
    const toggle = document.getElementById(id)
    trigger.setAttribute("role", "button")
    trigger.setAttribute("aria-label", labels[i])
    trigger.tabIndex = 0
    const update = () => trigger.setAttribute("aria-expanded", String(toggle.checked))
    update()
    toggle.addEventListener("change", update)
    trigger.addEventListener("keydown", event => {
      // Material already activates a focused label on Enter.
      if (event.key === " ") {
        event.preventDefault()
        trigger.click()
      }
    })
  }

  if (!document.querySelector(".mermaid")) return
  let opener
  document.addEventListener("click", event => {
    const button = event.target.closest(".diagram-zoom-button")
    if (button) opener = button
  }, true)

  function prepareDialog(dialog) {
    const controls = [...dialog.querySelectorAll("button")]
    dialog.setAttribute("aria-label", labels[3])
    controls.forEach((button, i) => {
      button.setAttribute("aria-label", labels[4 + i])
      if (i >= 2) button.textContent = labels[4 + i]
    })
    function focus() {
      if (dialog.hidden) opener?.focus()
      else controls.at(-1).focus()
    }
    new MutationObserver(focus).observe(dialog, { attributeFilter: ["hidden"] })
    dialog.addEventListener("keydown", event => {
      if (event.key !== "Tab") return
      event.preventDefault()
      const next = controls.indexOf(document.activeElement) + (event.shiftKey ? -1 : 1)
      controls[(next + controls.length) % controls.length].focus()
    })
    focus()
  }

  const buttons = new MutationObserver(() => {
    for (const button of document.querySelectorAll(".diagram-zoom-button")) {
      if (button.textContent !== labels[2]) button.textContent = labels[2]
      button.setAttribute("aria-label", labels[2])
    }
    const dialog = document.querySelector(".diagram-lightbox")
    if (dialog) {
      buttons.disconnect()
      prepareDialog(dialog)
    }
  })
  buttons.observe(document.body, { childList: true, subtree: true })
})()
