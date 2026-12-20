# Make · type

[type-04] Balance headings and keep paragraphs free of one-word last lines (in CSS: `text-wrap: balance` for headings, `pretty` for body).
Why: a heading that breaks with one word alone on its last line reads as unfinished, and the browser can fix it for free.
Not when: the line breaks are set by hand on purpose (a poster-like headline); then they're a decision.
Check: every heading has a balanced wrap or deliberate breaks.

[type-05] Set numbers that get compared or scanned (prices, times, counts, tables) in tabular figures.
Why: proportional figures shift column alignment and make numbers jump when they update.
Not when: a single number set as display type, where proportional figures look better.
Check: numeric columns and live-updating numbers use tabular figures.

[type-13] On touch screens, set form inputs at 16px or larger.
Why: phones zoom into smaller fields on focus and stay zoomed, so the layout breaks at the moment someone starts typing.
Not when: surfaces used only with a mouse; dense desktop tools keep their scale.
Check: a coarse-pointer rule sets inputs to at least 16px.
