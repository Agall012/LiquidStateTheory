// Highlight a page's connections on the roadmap when it is hovered or focused.
document.querySelectorAll(".concept-map").forEach((figure) => {
  const edges = [...figure.querySelectorAll(".map-edges path")];
  const nodes = [...figure.querySelectorAll(".map-nodes a")];
  const show = (slug) => {
    figure.classList.toggle("focused", Boolean(slug));
    edges.forEach((e) => e.classList.toggle("on", e.dataset.from === slug || e.dataset.to === slug));
    const near = new Set([slug]);
    edges.forEach((e) => { if (e.dataset.from === slug) near.add(e.dataset.to); if (e.dataset.to === slug) near.add(e.dataset.from); });
    nodes.forEach((n) => n.classList.toggle("on", Boolean(slug) && near.has(n.dataset.node)));
  };
  nodes.forEach((n) => {
    n.addEventListener("mouseenter", () => show(n.dataset.node));
    n.addEventListener("focus", () => show(n.dataset.node));
    n.addEventListener("mouseleave", () => show(null));
    n.addEventListener("blur", () => show(null));
  });
});
