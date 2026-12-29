// A local illustration of the two rules in question 13, independent of Electum.
for (const demo of document.querySelectorAll(".emergat-faq .emergat-vote")) {
  const votes = Array.from(demo.querySelectorAll("select"));
  const [early, late] = demo.querySelectorAll(".results > div");

  function show(panel, accepted, reason, tally) {
    panel.querySelector("strong").textContent = accepted ? "Przyjęto" : reason;
    panel.querySelector("span").textContent = tally;
    panel.dataset.accepted = String(accepted);
  }

  function count() {
    const present = votes.filter(vote => vote.value !== "absent").length;
    const yes = votes.filter(vote => vote.value === "yes").length;
    const quorum = present >= 2;
    show(early, quorum && yes * 2 > present,
      quorum ? "Brak większości" : "Brak kworum",
      `Oddano ${present} z 3 głosów. Za wnioskiem ${yes}.`);
    show(late, yes === 3, "Brak jednomyślności", `Za wnioskiem ${yes} z 3.`);
  }

  demo.addEventListener("change", count);
  demo.querySelector("button").addEventListener("click", () => {
    for (const vote of votes) {
      vote.selectedIndex = Array.from(vote.options).findIndex(o => o.defaultSelected);
    }
    count();
  });
  count();
  for (const control of demo.querySelectorAll(":scope > [hidden]")) {
    control.hidden = false;
  }
}
