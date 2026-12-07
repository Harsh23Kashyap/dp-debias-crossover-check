import "./base.css";
import "./site.css";
import { loadData, type StudyData } from "./data";
import { readPrefs, writePrefs } from "./prefs";
import { Playback, reducedMotion } from "./playback";
import { downloadJson } from "./export";
import { drawChart } from "./chart";

export interface Case {
  id: string; prior: string; prior_label: string; fit: string; fit_label: string;
  crossover: number; peak_n: number; peak_ratio: number; ratio_300: number;
  rel_bias_g_1: number; rel_bias_g_13: number;
  n: number[]; sd_mu: number[]; sd_mss: number[];
}
type Data = StudyData & { cases: Case[]; paper: Record<string, { value: string; claim: string }> };

const PREFS_KEY = "study-132-case";
const STEPS = 25;
const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;
const $ = <T extends HTMLElement>(sel: string) => document.querySelector<T>(sel)!;

function el(tag: string, text?: string, cls?: string): HTMLElement {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (cls) node.className = cls;
  return node;
}

function fillClaims(data: Data): void {
  const byId = new Map(data.claims.map((c) => [c.id, c as typeof c & { label?: string }]));
  document.querySelectorAll<HTMLElement>("[data-claim]").forEach((slot) => {
    const claim = byId.get(slot.dataset.claim!);
    if (!claim) return;
    slot.replaceChildren(el("span", claim.text), el("span", ` ${claim.id}, ${claim.label ?? ""}`, "label"));
  });
  $("#provenance").textContent = `Data sha256 ${data.data_sha256}, package version ${data.package_version}.`;
}

const bias = (v: number, fit: string) => (fit === "exact" ? "below 1e-59" : v.toPrecision(3));

function render(data: Data): void {
  fillClaims(data);
  const cases = new Map(data.cases.map((c) => [c.id, c]));
  const priors = [...new Map(data.cases.map((c) => [c.prior, c.prior_label])).entries()];
  const prefs = readPrefs(PREFS_KEY, { prior: priors[0][0], fit: "exact", compare: false });
  if (!priors.some(([p]) => p === prefs.prior)) prefs.prior = priors[0][0];
  if (prefs.fit !== "exact" && prefs.fit !== "appendix_b1") prefs.fit = "exact";

  const select = $<HTMLSelectElement>("#prior");
  select.replaceChildren(...priors.map(([value, label]) => { const o = el("option", label) as HTMLOptionElement; o.value = value; return o; }));
  select.value = prefs.prior;
  $<HTMLInputElement>(prefs.fit === "exact" ? "#fit-exact" : "#fit-b1").checked = true;
  $<HTMLInputElement>("#compare").checked = !!prefs.compare;

  let upTo = STEPS;
  const current = () => cases.get(`${select.value}/${(document.querySelector<HTMLInputElement>("input[name=fit]:checked")!).value}`)!;
  const other = (c: Case) => cases.get(`${c.prior}/${c.fit === "exact" ? "appendix_b1" : "exact"}`)!;

  function update(): void {
    const c = current();
    const o = other(c);
    const compare = $<HTMLInputElement>("#compare").checked;
    writePrefs(PREFS_KEY, { prior: c.prior, fit: c.fit, compare });
    drawChart($("#chart"), c, compare ? o : null, Number(data.paper.crossover.value), upTo / STEPS);
    $("#chart-caption").textContent = `SD(M_SS) and SD(M_U) over n, log scale, ${c.prior_label}, ${c.fit_label}. The solid rule marks this case's crossover; the dashed rule marks the paper's.`;

    const sheet = $("#result");
    const dl = el("dl", undefined, "pair-list");
    const rows: [string, string][] = [
      ["Case", `${c.prior_label}, ${c.fit_label}`],
      ["Crossover", `n = ${c.crossover}`],
      ["Peak ratio", `${c.peak_ratio.toFixed(2)} at n = ${c.peak_n}`],
      ["Ratio at n = 300", c.ratio_300.toFixed(4)],
      ["Bias of g at n = 1", bias(c.rel_bias_g_1, c.fit)],
      ["Bias of g at n = 13", bias(c.rel_bias_g_13, c.fit)],
      ["Stored in", `${data.source && (data.source as { cells: string }).cells}#/${c.id}`],
    ];
    for (const [k, v] of rows) dl.append(el("dt", k), el("dd", v, k === "Stored in" ? "mono" : "fig"));
    sheet.replaceChildren(el("h3", "Selected case"), dl,
      el("p", "Every prior gives identical figures under each fit; claim C2 explains why.", "muted"));

    const table = $("#compare-table");
    const head = el("tr");
    for (const h of ["Source", "Crossover", "Peak ratio", "Ratio at n = 300"]) { const th = el("th", h); th.setAttribute("scope", "col"); head.append(th); }
    const row = (label: string, cells: string[], cls?: string) => {
      const tr = el("tr", undefined, cls); const th = el("th", label); th.setAttribute("scope", "row"); tr.append(th, ...cells.map((t) => el("td", t, "fig"))); return tr;
    };
    const fmt = (x: Case) => [`n = ${x.crossover}`, `${x.peak_ratio.toFixed(2)} at n = ${x.peak_n}`, x.ratio_300.toFixed(4)];
    const caption = el("caption", "Selected case against the paper and the other fit for the same prior");
    table.replaceChildren(caption, el("thead"), el("tbody"));
    table.querySelector("thead")!.append(head);
    table.querySelector("tbody")!.append(
      row("Paper, Section 5 (read from figures)", [`n = ${data.paper.crossover.value}`, `near ${data.paper.peak_ratio.value}`, `about ${data.paper.ratio_300.value}`]),
      row(`This case: ${c.fit_label}`, fmt(c), "selected"),
      row(`Other fit: ${o.fit_label}`, fmt(o)),
    );
  }

  const playstate = $("#playstate");
  const playBtn = $<HTMLButtonElement>("#play");
  const playback = new Playback(STEPS + 1, 120, (i) => { upTo = i; update(); }, (s) => {
    playstate.textContent = s;
    playBtn.textContent = s === "playing" ? "Pause" : "Trace curves";
  });
  const syncMotion = () => { playBtn.hidden = reducedMotion.matches; if (reducedMotion.matches) { upTo = STEPS; update(); } };
  reducedMotion.addEventListener("change", syncMotion);
  playBtn.addEventListener("click", () => {
    if (playBtn.textContent === "Pause") { playback.pause(); return; }
    if (upTo >= STEPS) playback.jump(0);
    playback.play();
  });
  $("#reset").addEventListener("click", () => { playback.pause(); playback.jump(STEPS); playstate.textContent = "full curves shown"; });
  select.addEventListener("change", update);
  document.querySelectorAll("input[name=fit]").forEach((r) => r.addEventListener("change", update));
  $("#compare").addEventListener("change", update);
  $("#export").addEventListener("click", () => {
    const c = current();
    const compare = $<HTMLInputElement>("#compare").checked;
    const pick = (x: Case) => ({ id: x.id, prior_label: x.prior_label, fit_label: x.fit_label, crossover: x.crossover, peak_n: x.peak_n, peak_ratio: x.peak_ratio, ratio_300: x.ratio_300 });
    downloadJson(`case-${c.prior}-${c.fit}.json`, {
      case: pick(c),
      compared_with: compare ? pick(other(c)) : null,
      paper: Object.fromEntries(Object.entries(data.paper).map(([k, v]) => [k, v.value])),
      source: data.source,
    }, data, ["C1", "C3", "C4", "C5", "C6"]);
  });
  syncMotion();
  update();
}

async function start(): Promise<void> {
  status.hidden = false;
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  errorBox.hidden = true;
  try {
    const data = (await loadData()) as Data;
    if (!Array.isArray(data.cases) || !data.paper) throw new Error("unexpected data shape");
    render(data);
    app.hidden = false;
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    status.hidden = true;
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
