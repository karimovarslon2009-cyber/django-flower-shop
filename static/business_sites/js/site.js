(() => {
  const box = document.querySelector("[data-composer]");
  if (!box) return;
  const layer = box.querySelector("[data-flowers]");
  const rows = [...box.querySelectorAll("[data-flower]")];
  const count = Object.fromEntries(rows.map((r) => [r.dataset.flower, 0]));
  count.atirgul = 5; count.lola = 3;
  const ns = "http://www.w3.org/2000/svg";
  const money = (n) => `${n}`.replace(/\B(?=(\d{3})+(?!\d))/g, " ") + " so‘m";
  const draw = () => {
    layer.replaceChildren();
    let i = 0, total = 0;
    const parts = [];
    rows.forEach((row) => {
      const n = count[row.dataset.flower];
      row.querySelector("b").textContent = n;
      total += n * Number(row.dataset.price);
      if (n) parts.push(`${n} ${row.dataset.flower}`);
      for (let k = 0; k < n; k += 1, i += 1) {
        const angle = i * 2.399963;
        const dist = 15 * Math.sqrt(i);
        const x = 150 + Math.cos(angle) * dist;
        const y = 120 + Math.sin(angle) * dist * 0.75;
        const stem = document.createElementNS(ns, "path");
        stem.setAttribute("d", `M${x} ${y}L150 220`);
        stem.setAttribute("stroke", "#4f8a4b");
        stem.setAttribute("stroke-width", "2");
        const head = document.createElementNS(ns, "circle");
        head.setAttribute("cx", x); head.setAttribute("cy", y); head.setAttribute("r", 17);
        head.setAttribute("fill", row.dataset.color);
        head.setAttribute("stroke", "#00000022");
        layer.prepend(stem); layer.append(head);
      }
    });
    box.querySelector("[data-sum-text]").textContent = i ? `${i} ta gul` : "Gullarni qo‘shing";
    box.querySelector("[data-sum]").textContent = i ? money(total) : "";
    const link = box.querySelector("[data-order]");
    link.href = `${link.pathname}?bouquet=${encodeURIComponent(parts.join(", ") || "Florist tanlovi")}&topic=${encodeURIComponent("Yig‘ilgan buket: " + (i ? money(total) : ""))}`;
  };
  rows.forEach((row) => {
    row.querySelector("[data-plus]").addEventListener("click", () => { if (count[row.dataset.flower] < 51) { count[row.dataset.flower] += 1; draw(); } });
    row.querySelector("[data-minus]").addEventListener("click", () => { if (count[row.dataset.flower] > 0) { count[row.dataset.flower] -= 1; draw(); } });
  });
  draw();
})();
