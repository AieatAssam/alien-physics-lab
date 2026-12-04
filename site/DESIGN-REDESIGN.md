# Redesign spec: "journal of record" (Hallmark, theme Editorial, full depth)

The site stops looking like a dark AI-startup landing page and becomes the printed gazette of a research
community: warm white paper, black condensed heads, serif reading text, heavy ink rules, square corners,
one printer's green. Dense and factual like a newspaper front page, not hero + CTA + feature grid.
Experiment replays are the photographs: dark "plates" set into the paper.

## Hard rules (every agent)
- Keep every route, link href, id, data-* attribute, handler, data call and UI SDK element (`ui-*`). Change markup and CSS only. Do not rename exports. Do not touch build_data.py, data.ts types, tests.
- Keep every fact shown today. Do not invent numbers, quotes or claims. Wording may be tightened only.
- Colours and fonts ONLY through tokens in site/src/styles/tokens.css. No literal colour or font-family elsewhere.
- Radius 0 everywhere. No pills, no shadows, no gradients, no glow, no cards-in-cards, no emoji, no decorative dots.
- No uppercase/tracked labels, no eyebrow above a heading, no mono font anywhere (the old `.readout` mono is gone: labels are the display face at weight 500).
- No middle-dot separated meta strings; no arrows glued to links.
- Never `transition: all`; animate only transform/opacity/colour. Every control has :hover, :focus-visible, :active, :disabled.
- Phone (375px): no horizontal page scroll, 16px gutters, grids collapse to one column with `minmax(0,1fr)`.
- Prose measure 45 to 70ch. Heads never serif; serif never in h1-h3.
- Do not commit or push. Do not start servers or browsers. Finish with `cd site && npx tsc --noEmit -p .` clean.
- Never read or print anything in /Users/aieat/git/alien-physics-universe.

## Tokens (tokens.css, owned by the system agent)
Editorial theme: --color-paper oklch(97% 0.007 86), -paper-2 94%, -paper-3 91%; --color-ink oklch(16% 0.012 280), --color-ink-2 29%,
--color-muted oklch(48% 0.010 75); --color-rule oklch(85% 0.009 85), --color-rule-2 oklch(64% 0.010 80);
--color-accent oklch(49% 0.130 152) (green), --color-accent-ink, --color-focus; --rule-hair 1px, --rule-heavy 4px;
--font-display "Bricolage Grotesque" (heads: weight 800, font-variation-settings "wdth" 75, "opsz" 96; labels: weight 500, "opsz" 12, full width);
--font-body "Source Serif 4" 18px/1.55. Spacing/type scale names unchanged (--space-*, --text-*).
Plate tokens for the dark replay chamber: --plate-bg, --plate-grid, --plate-rule, --plate-ink. Species colours --species-A..E stay bright
(used only on plates); --species-A-ink..E-ink are dark variants (>=4.5:1 on paper) for any species colour shown on paper.
Status: accepted = accent green; contested = --color-warn (a dark ochre); retracted = --color-error (dark red); submitted/superseded = muted.

## Shared classes (app.css, owned by the system agent; view agents USE these, never redefine)
- `.opens`: section start: 4px ink top rule, padding-top var(--space-md). Put the section h2 flush under it.
- `.section-head`: h2 in display face, --text-section. `.display-s`: page h1.
- `.standfirst`: serif, --text-lead to --text-xl, ink, line-height 1.25, max 40ch.
- `.label`: display face 500, --text-sm, muted, sentence case. (`.readout` is kept as an alias of `.label` with tabular lining figures.)
- `.rows`: a `ul`/`ol` of hairline-parted rows; each `li` a grid (`.rows__title` condensed head ~--text-title, `.rows__note` serif, `.rows__meta` label at the far edge).
- `.figures`: ink band (ink background, paper type), a row of `.figure` blocks parted by hairlines: `.figure__num` display --text-display-s, `.figure__label` label.
- `table.ledger`: heavy ink rule on top, rule-2 under thead, hairline rows, th in label face, numerals tabular; wrap in `.ledger-wrap` (overflow-x:auto) on phones.
- `.btn .btn-primary` ink block, `.btn-secondary` 1px ink outline; both square, 44px+.
- `.tag[data-status]` / `.badge[data-status]`: square outlined label; accepted is the one filled green.
- `.plate`: the dark replay frame. `.well`: paper-2 with a rule-2 top hairline. `.link`: hairline underline, green on hover.
- `.grid-2`, `.container` unchanged in meaning.
View agents put view CSS in their own file site/src/styles/views/<view>.css with class names prefixed by the view name, and never edit app.css.
