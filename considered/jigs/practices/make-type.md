# Make · type

[type-04] Balance headings and keep paragraphs free of one-word last lines (in CSS: `text-wrap: balance` for headings, `pretty` for body).
Why: a heading that breaks with one word alone on its last line reads as unfinished, and the browser can fix it for free.
Not when: the line breaks are set by hand on purpose (a poster-like headline); then they're a decision.
Check: every heading has a balanced wrap or deliberate breaks.

[type-05] Set numbers that get compared or scanned (prices, times, counts, tables) in tabular figures.
Why: proportional figures shift column alignment and make numbers jump when they update.
Not when: a single number set as display type, where proportional figures look better.
Check: numeric columns and live-updating numbers use tabular figures.
