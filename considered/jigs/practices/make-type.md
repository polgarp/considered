# Make · type

[type-04] Balance headings and keep paragraphs free of one-word last lines (in CSS: `text-wrap: balance` for headings, `pretty` for body).
Why: a heading that breaks with one word alone on its last line reads as unfinished, and the browser can fix it for free.
Not when: the line breaks are set by hand on purpose (a poster-like headline); then they're a decision.
Check: every heading has a balanced wrap or deliberate breaks.

[type-05] Let figures fit their job: numbers that get compared or scanned (prices, times, counts, tables) in tabular lining figures, numbers inside running prose in the face's old-style figures where it has them.
Why: proportional figures shift column alignment and make numbers jump when they update.
Not when: a single number set as display type, where proportional figures look better.
Check: numeric columns and live-updating numbers use tabular figures; a label that marks state by weight keeps its width.

[type-13] On touch screens, set form inputs at 16px or larger.
Why: phones zoom into smaller fields on focus and stay zoomed, so the layout breaks at the moment someone starts typing.
Not when: surfaces used only with a mouse; dense desktop tools keep their scale.
Check: a coarse-pointer rule sets inputs to at least 16px.

[type-15] Use as few faces and levels as the content needs, and tune each text role as a whole: start from one family, add a face or a size only for a job the others can't do, let the surface's mode set how many levels there are, keep each level unmistakable, and set each role's size, weight, line height, measure and contrast together, by eye in the real face rather than by the number. Set the type scale and the spacing scale together, from one relation, so hierarchy uses both.
Why: every extra face or level is one more thing the reader has to decode; a few roles that are clearly different read as deliberate, and the same 16px is a different size in different faces.
Not when: reference material that genuinely nests (documentation, deep tables) needs more levels; a brand face may join a text face for display only.
Check: count the sizes and faces and name each one's job; neighbouring levels are clearly different; text in a row shares a baseline; a paired or fallback face matches on x-height; text on a dark ground is lighter in weight; leading tightens as size grows.
