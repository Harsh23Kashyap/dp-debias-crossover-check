import type { Case } from "./main";

const NS = "http://www.w3.org/2000/svg";
const W = 720, H = 400, M = { l: 56, r: 20, t: 32, b: 44 };

function node(tag: string, attrs: Record<string, string | number>, text?: string): SVGElement {
  const n = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, String(v));
  if (text !== undefined) n.textContent = text;
  return n;
}

// fraction in (0, 1] limits how much of the n range is drawn, for the user-started trace.
export function drawChart(host: HTMLElement, c: Case, other: Case | null, paperN: number, fraction: number): void {
  const series = [c.sd_mu, c.sd_mss, ...(other ? [other.sd_mu] : [])].flat();
  const lo = Math.floor(Math.log10(Math.min(...series)));
  const hi = Math.ceil(Math.log10(Math.max(...series)));
  const nMax = c.n[c.n.length - 1];
  const x = (n: number) => M.l + (n / nMax) * (W - M.l - M.r);
  const y = (v: number) => M.t + ((hi - Math.log10(v)) / (hi - lo)) * (H - M.t - M.b);
  const limit = nMax * Math.max(fraction, 0.001);

  const svg = node("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-labelledby": "chart-caption", class: "chart" });
  for (let e = lo; e <= hi; e++) {
    const v = 10 ** e;
    svg.append(node("line", { x1: M.l, x2: W - M.r, y1: y(v), y2: y(v), class: "grid" }));
    svg.append(node("text", { x: M.l - 8, y: y(v) + 4, "text-anchor": "end", class: "tick" }, e >= 0 ? String(v) : v.toFixed(-e)));
  }
  for (let n = 0; n <= nMax; n += 50) {
    svg.append(node("text", { x: x(n), y: H - M.b + 18, "text-anchor": "middle", class: "tick" }, String(n)));
  }
  svg.append(node("text", { x: (M.l + W - M.r) / 2, y: H - 6, "text-anchor": "middle", class: "axis" }, "Sample size n"));
  svg.append(node("text", { x: M.l, y: 14, class: "axis", "text-anchor": "start" }, "Standard deviation, log scale"));

  const path = (ns: number[], vs: number[]) => ns.map((n, i) => (n <= limit ? `${i ? "L" : "M"}${x(n).toFixed(1)},${y(vs[i]).toFixed(1)}` : "")).join("");
  svg.append(node("line", { x1: x(paperN), x2: x(paperN), y1: M.t, y2: H - M.b, class: "rule-paper" }));
  svg.append(node("text", { x: x(paperN) + 4, y: M.t + 12, class: "tag tag-paper" }, `paper n = ${paperN}`));
  svg.append(node("path", { d: path(c.n, c.sd_mss), class: "line-mss" }));
  if (other) svg.append(node("path", { d: path(other.n, other.sd_mu), class: "line-other" }));
  svg.append(node("path", { d: path(c.n, c.sd_mu), class: "line-mu" }));
  if (c.crossover <= limit) {
    svg.append(node("line", { x1: x(c.crossover), x2: x(c.crossover), y1: M.t, y2: H - M.b, class: "rule-cross" }));
    svg.append(node("text", { x: x(c.crossover) + 6, y: H - M.b - 8, class: "tag tag-cross" }, `crossover n = ${c.crossover}`));
  }
  const legend = node("g", { transform: `translate(${W - M.r - 210}, ${M.t + 40})` });
  const items: [string, string][] = [["line-mu", "SD(M_U), this case"], ["line-mss", "SD(M_SS)"], ...(other ? [["line-other", "SD(M_U), other fit"] as [string, string]] : [])];
  items.forEach(([cls, label], i) => {
    legend.append(node("line", { x1: 0, x2: 24, y1: i * 20, y2: i * 20, class: cls }));
    legend.append(node("text", { x: 32, y: i * 20 + 4, class: "legend" }, label));
  });
  svg.append(legend);
  host.replaceChildren(svg);
}
