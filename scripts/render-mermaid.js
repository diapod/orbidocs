// Run the same browser bundle as Material against local, inert diagram text.
(async () => {
  const sources = JSON.parse(document.getElementById("sources").textContent);
  const results = [];
  mermaid.initialize({ startOnLoad: false, securityLevel: "strict" });

  for (const [index, source] of sources.entries()) {
    document.body.replaceChildren();
    try {
      await mermaid.parse(source);
      const { svg } = await mermaid.render("diagram" + index, source);
      const template = document.createElement("template");
      template.innerHTML = svg;
      const diagram = template.content.querySelector("svg");
      if (!diagram || !diagram.hasChildNodes() ||
          diagram.querySelector(".error-icon, .error-text")) {
        throw new Error("Missing or invalid diagram SVG");
      }
      results.push(null);
    } catch (error) {
      results.push(String(error.message || error).slice(0, 500));
    }
  }

  // A partial run never emits a successful result.
  document.body.textContent = JSON.stringify(results);
})();
