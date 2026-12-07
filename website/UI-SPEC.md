# UI spec: debiasing a noisy count

## Audience and job

A reader who knows differential privacy, often the paper's authors or a student in the area, who wants to see in under a minute what Section 5 of arXiv 2502.13314v4 claims, how close a reimplementation came, and where it differs. The page's single job: let them pick one fitted case, look at its two standard deviation curves, compare it with the paper's reported values and the other fit, and save a record of that case.

## Direction

- Product: a study page for one accuracy result about debiasing a statistic computed from a noisy count.
- Character: exact, ledger-like, unhurried.
- World: a statistical agency's disclosure review sheet, where a released count arrives with Laplace noise and a reviewer checks each derived figure against its source line. Graphite on off-white paper, one ink stamp colour.
- Moment: the single measured chart, two SD curves over n on a log scale, drawn with care.
- Signature: the crossover rule. A thin vertical rule at the sample size where SD(M_U) falls under SD(M_SS), tagged with its n in mono, and a dashed ghost rule at the paper's n = 13. It appears in the chart and nowhere else.

## Type pairing

Athelas for headings (a book face, fits the reviewer's sheet), Avenir Next for text and controls, Menlo for figures, n values and file paths. All are macOS system faces, so the site loads no font files; fallbacks are Georgia, system sans and ui-monospace. Weights 400 and 500 only, sentence case, no tracked capitals.

## Palette with contrast

Light: paper #f7f6f2, raised sheet #ecebe5, text #23211e (14.85), secondary #57534c (7.07), muted #67625a (5.59, 5.06 on the sheet), accent mulberry ink #600e4c (11.67), button text #ffffff on accent (12.62), M_SS line #4a4741 (8.56), paper reference rule #857f75 (3.67, ui). Dark: #1c1b19 ground, #272522 sheet, text #ecebe6 (14.42), secondary #bdb8ae, muted #a39e94 (6.45), accent #e8a6d2 (8.86), button text #1c1b19 on accent, M_SS line #c9c4ba, reference rule #8f8a80 (5.01). Every pair is in palette.json and checked by `prt contrast`. Hairlines are text colour at 10% opacity and carry no information.

## Spacing

4px grid: 8, 12, 16, 24, 32, 48, 64. Sheet padding 24, page edge 24 to 32, section break 64. Headings get more space above than below.

## Layout archetype

Review sheet split. First screen: the question on the left, the paper's result and our matching large-n check beside it as a short label/value sheet, one action ("Open the case explorer"). Below: the paper, our reproduction, our extension (where the crossover differs, framed as a difference in setup), the case explorer, then disclosures for methods, limits, evidence and sources.

## Signature visualisation

SVG line chart, n from 0 to 300 on x, SD on a log y axis. SD(M_SS) graphite solid, SD(M_U) for the selected case in accent, the compared fit's SD(M_U) dashed graphite when compare is on. The crossover rule and the paper's dashed rule at n = 13. Axis labels in Menlo, muted. No hover readouts, so every figure on the page traces to claims.json.

## Control states

Case select (prior), fit radio group (exact, appendix b = 1), compare checkbox, Play/Pause and Reset for the curve trace, Export record button. Each has hover (surface step), focus (3px accent ring), checked (accent fill), disabled (muted, Pause disabled when idle). Loading text with aria-busy; error box with Retry.

## Motion

One optional trace: Play draws the curves from n = 0 to 300 in 25 steps at 120 ms each, finite, pausable, pauses on hidden tabs. Under reduced motion the Play button is hidden and the full curve shows at once. No entrance animations, no hover scaling; transitions on colour and background only, 120 ms ease-out.

## Copy tone

Plain and specific, every number with its setting and denominator, claim sentences copied verbatim from claims.json with their evidence label. No exclamation marks, no trailing periods on labels.

## References used

1. Unslop by Damir Sokolovsky (CC BY 4.0), SKILL.md and references/signs.md: one accent, quiet chrome, one main chart with one accent, sentence case, no glows. Decided the restraint and the single-moment rule.
2. The paper's own Figures 1 to 3 (arXiv 2502.13314v4, Section 5): log-scale SD over n with the two mechanisms. Decided the chart form and axes so a reader can hold ours next to theirs.
3. /ui skill spacing and type scale: decided the 4px steps, 1.25 type ratio and 75ch reading measure.
4. Census-style disclosure review sheets as a material reference (no specific document copied): decided the paper ground, ruled label/value rows and the ink-stamp accent.
