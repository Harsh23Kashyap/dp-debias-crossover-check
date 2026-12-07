# Unslop review

Checklist: unslop by Damir Sokolovsky, SKILL.md and references/signs.md (commit 620163e, CC BY 4.0). Screenshots looked at: 3 of 3 allowed (qa/screenshots/desktop-home.png and phone-text-250.png after the second QA run, tablet-text-200.png after the third).

## Direction

- Product: a study page for one accuracy result about debiasing a mean computed from a noisy count.
- Character: exact, ledger-like, unhurried.
- World: a disclosure review sheet; graphite on off-white paper with one mulberry ink accent (#600e4c, dark #e8a6d2).
- Moment: the one measured chart of SD(M_SS) and SD(M_U) over n.
- Signature: the crossover rule, a solid accent rule at this case's crossover and a dashed rule at the paper's n = 13, used only in the chart.

## Signs found and what changed

- Dead empty band under the first screen on desktop (the lead had a viewport min-height while its content was shorter). Fixed: the lead now takes its content height with fixed padding.
- Chart tags collided: the crossover tag sat on the paper's dashed rule near the top. Fixed: the crossover tag moved to the foot of its rule and reads "crossover n = 6", the paper tag stays at the top.
- Four equal sheets in a three-column grid left one orphan card in the extension section. Fixed: that grid now runs two columns.
- Rotated y-axis label read as a narrow squeezed column at 200% text. Fixed: horizontal label above the plot.
- Chart text shrank below a readable size on a phone at 250% text. Fixed: the chart sits in a named, focusable scroll region with a 600px minimum width.

## Signs checked and not present

No gradients, glows, gradient text, emoji, badges, pills, uppercase tracked labels, italic emphasis, exclamation marks, hype words or looping motion. Weights are 400 and 500. One accent, used for the primary action, the selected case's curve, its crossover rule and key figures. Numbers use tabular figures. Motion is one user-started, finite trace that is hidden under reduced motion.

## Left as is

- At 200% text on a tablet the chart's own labels stay at chart scale while page text doubles; they remain legible, and the same figures are repeated as text in the selected-case sheet and the comparison table.
- C5 appears twice, on the first screen and in the reproduction section, because the first screen needs the matching result and the reproduction section needs its own claim under its own heading.

## QA runs

Run 1: 37 of 41 passed (narrow text at 200% and 250%, Lighthouse layout shift on mobile and desktop). Run 2: 40 of 41 passed (chart text at 250%). Run 3, after the Unslop fixes: 41 of 41 passed. Reports for runs 1 and 2 are in qa/history/.
