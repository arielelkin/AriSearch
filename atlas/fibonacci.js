const FibonacciVoronoi = (() => {
  const phi = (1 + Math.sqrt(5)) / 2;
  const alpha = 1 / (phi * phi);
  const meanGap = phi + (1 - phi) * alpha;
  const mod = (x, y) => ((x % y) + y) % y;
  const context = (a, b) => a === phi ? (b === phi ? 0 : 1) : 2;
  const kinds = [[phi, phi], [phi, 1], [1, phi]];
  const gap = n => Math.floor((n + 1) * alpha) === Math.floor(n * alpha) ? phi : 1;
  const position = n => n * phi + (1 - phi) * Math.floor(n * alpha);
  const colorsUsed = minimum => Math.max(3, minimum);
  const colorsByShape = {
    clay: ["#df9f70", "#77a99a", "#b99bc4", "#21453d"],
    blue: ["#c0d8e6", "#426889", "#86aac7", "#193b5b"],
    garden: ["#efcbd5", "#8b9771", "#e7c493", "#473e46"]
  };
  function shape(a, b) {
    const ix = .5 - a / 2;
    const top = x => 1 + Math.min((.5 - a) ** 2 - 2 * (.5 - a) * x, .25 - x) / 4;
    const upper = [-a / 2, ix, b / 2].map(x => [x, top(x)]);
    return upper.concat(upper.slice().reverse().map(([x, y]) => [x, -y]));
  }
  const prototypes = kinds.map(([a, b]) => shape(a, b));
  const reflected = prototypes.map(p => p.map(([x, y]) => [-x, y]));
  function tile(n, m) {
    const odd = mod(m, 2), a = gap(n - 1), b = gap(n);
    const kind = odd ? context(b, a) : context(a, b);
    return {x: position(n) + odd / 2, y: 2 * m, kind,
      vertices: (odd ? reflected : prototypes)[kind]};
  }
  const colorId = (n, m, minimum) => mod(n + 2 * mod(m, 2), colorsUsed(minimum));
  function record() {
    return {id: "staggered-fibonacci-voronoi", special: "fibonacci", name: "Staggered Fibonacci Voronoi",
      group: "Three hexagons", doc: "research/searches/staggered-fibonacci-voronoi-sol-2026-10-19.md",
      details: "Rows repeat after a vertical translation of four units. Long and short gaps follow the Fibonacci sequence across each row. The three hexagons have different areas.",
      faces: prototypes, kinds: [0, 1, 2], basis: null};
  }
  function draw(g, w, h, options = {}) {
    const {zoom = 1, pan = [0, 0], mode = "clay", minimum = 3,
      period = false, thumbnail = false} = options;
    const s = (thumbnail ? Math.min(w / 5.2, h / 3.2) : Math.min(w / 8, h / 5.8)) * zoom;
    if (!(s > 0) || !w || !h) return;
    const ox = w / 2 + pan[0], oy = h / 2 + pan[1];
    const colors = colorsByShape[mode] || colorsByShape.clay;
    const ink = mode === "graph" ? "#253c3c" : mode === "bands" ? "#3d3f39" : colors[3];
    // Build the visible finite run of Fibonacci columns, and reuse only its exact vertical repeat.
    const dpi = g.getTransform().a;
    const strip = document.createElement("canvas");
    strip.width = Math.ceil(w * dpi);
    strip.height = Math.min(2048, Math.max(1, Math.round(4 * s * dpi)));
    const ctx = strip.getContext("2d");
    const sy = strip.height / (4 * s);
    ctx.setTransform(strip.width / w, 0, 0, sy, 0, 0);
    ctx.fillStyle = ink;
    ctx.fillRect(0, 0, w, 4 * s);
    ctx.lineJoin = "round";
    ctx.strokeStyle = ink;
    ctx.lineWidth = Math.max(.18, Math.min(2, s * .017));
    const lo = Math.floor((-ox / s - 2) / meanGap) - 1;
    const hi = Math.ceil(((w - ox) / s + 2) / meanGap) + 1;
    for (let n = lo; n <= hi; n++) {
      for (let m = -2; m <= 0; m++) {
        const t = tile(n, m);
        ctx.fillStyle = mode === "graph" ? palette(colorId(n, m, minimum)) :
          mode === "bands" ? ["#e7bb80", "#9db9a7", "#aa8eaf", "#9cbdc9"][mod(n + 2 * mod(m, 2), 4)] : colors[t.kind];
        ctx.beginPath();
        for (const [j, [vx, vy]] of t.vertices.entries()) {
          const x = ox + s * (t.x + vx), y = -s * (t.y + vy);
          if (j === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
      }
    }
    const pattern = g.createPattern(strip, "repeat-y");
    pattern.setTransform(new DOMMatrix([w / strip.width, 0, 0, 4 * s / strip.height, 0, mod(oy, 4 * s)]));
    g.fillStyle = pattern;
    g.fillRect(0, 0, w, h);
    if (period) {
      // Anchor the period vector in the viewport. Its endpoints always differ by (0,4).
      const x = Math.max(14, w * .17), y = h / 2 + 2 * s, tip = y - 4 * s;
      const arrow = Math.min(8, s / 2);
      g.beginPath();
      g.moveTo(x, y); g.lineTo(x, tip);
      g.moveTo(x - arrow, tip + arrow); g.lineTo(x, tip); g.lineTo(x + arrow, tip + arrow);
      g.strokeStyle = "#fffbe8"; g.lineWidth = 5; g.stroke();
      g.strokeStyle = "#182b28"; g.lineWidth = 2; g.stroke();
    }
  }
  return {record, draw, colorsUsed, colorId, tile, colorsByShape};
})();
