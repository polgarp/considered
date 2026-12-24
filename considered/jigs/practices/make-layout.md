# Make · layout

[layout-01] Use structural devices (numbers, rules, borders, labels, eyebrows, icons) only when they carry information about the content.
Why: structure is read as meaning; numbering a list that isn't a sequence, or labelling what is already obvious, adds noise and looks templated.
Not when: the content really is a sequence or a set that needs naming; then the device is the information.
Check: every numbered marker sits on a real sequence; every label above content says something the content doesn't; no row of icons in tinted tiles decorates a list of features.

[layout-03] Size first screens and heroes with small viewport units (`svh`) and app shells and overlays with dynamic ones (`dvh`), and keep fixed elements clear of the device's safe areas, which needs `viewport-fit=cover`, and of the content they cover: anchors and focus land below a sticky header, and on a short screen (a phone on its side) fixed bars shrink or scroll away.
Why: on phones `100vh` ignores the browser's toolbars and fixed bars sit under the home indicator or notch, so the layout breaks exactly where most visitors are.
Not when: there is nothing full-height or fixed on the screen.
Check: no `100vh` or `100vw` for full-size areas; fixed bars pad with `env(safe-area-inset-*)` and the viewport meta has `viewport-fit=cover`; a sticky header is matched by `scroll-padding-top`; a scrolling overlay contains its scroll (`overscroll-behavior: contain`); at 750×340, fixed bars together take less than a fifth of the height.

[layout-05] Group by space first, then by background, and only then by lines; keep the gap between groups clearly larger than the gaps inside them; use cards only for items that are equivalent and separable, and don't put a card inside a card.
Why: cards are the lazy container: when everything is a card, grouping stops carrying meaning and the page reads as a kit.
Not when: items really are separate objects the person moves, opens or compares one by one.
Check: no nested cards; card groups contain items of the same kind; gaps between groups are at least twice those inside; no stack of hairline rules doing a gap's job.

[layout-06] Let components that appear at different widths respond to their container (container queries), and keep the DOM and focus order the same as the visual order when the layout rearranges.
Why: a component sized by the viewport breaks in a sidebar; a visual reorder that the keyboard doesn't follow strands keyboard and screen-reader users.
Not when: a component that only ever appears in one place.
Check: reused components use `@container`; no `order:` or grid placement that contradicts source order.

[layout-10] In a row that mixes fixed and fluid parts, decide what gives way: icons, avatars, badges and trailing actions keep their size, the text shrinks and then wraps or truncates, and long unbroken strings break only where they must.
Why: rows are built against short sample data and fail on the first long name or email, squashing the avatar or pushing the action off screen.
Not when: a row with one part only.
Check: fluid text columns have `min-width: 0`; fixed parts don't shrink; long strings people type (emails, links) may break anywhere.

[layout-11] Choose truncation per field: wrap what identifies (names, titles), cut secondary detail at the end, cut values that differ at the end in the middle, never truncate numbers or anything people compare, and let every truncated value be read in full.
Why: one blanket ellipsis hides the part that matters; a list of identical-looking truncated names is useless.
Not when: content that is never longer than its space (content ranges say so).
Check: no ellipsis on identifying fields or numbers; truncated values can be read in full by keyboard and touch, not only by hovering a title.

[layout-14] Size and align by eye, not by the bounding box: icons, type and shapes sit on their visual centre and edge, round shapes overshoot square ones slightly, and a nested corner takes the outer radius minus the gap between them.
Why: geometry that is exactly equal on paper looks wrong in use (a triangle in a circle looks off-centre, equal radii look pinched when nested), and these small misses are what makes a page feel unfinished.
Not when: data and charts, where position encodes value and must stay exact.
Check: icons beside text line up with the text, not their boxes; nested corners are concentric.
