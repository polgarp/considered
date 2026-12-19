# Make · layout

[layout-01] Use structural devices (numbers, rules, borders, labels, eyebrows) only when they carry information about the content.
Why: structure is read as meaning; numbering a list that isn't a sequence, or labelling what is already obvious, adds noise and looks templated.
Not when: the content really is a sequence or a set that needs naming; then the device is the information.
Check: every numbered marker sits on a real sequence; every label above content says something the content doesn't.

[layout-03] Size full-height areas with dynamic viewport units, and keep fixed elements clear of the device's safe areas.
Why: on phones `100vh` ignores the browser's toolbars and fixed bars sit under the home indicator or notch, so the layout breaks exactly where most visitors are.
Not when: there is nothing full-height or fixed on the screen.
Check: no `100vh` for full-height areas; fixed bars pad with `env(safe-area-inset-*)`.

[layout-05] Group by proximity first; use cards only for items that are equivalent and separable, and don't put a card inside a card.
Why: cards are the lazy container: when everything is a card, grouping stops carrying meaning and the page reads as a kit.
Not when: items really are separate objects the person moves, opens or compares one by one.
Check: no nested cards; card groups contain items of the same kind.

[layout-06] Let components that appear at different widths respond to their container (container queries), and keep the DOM and focus order the same as the visual order when the layout rearranges.
Why: a component sized by the viewport breaks in a sidebar; a visual reorder that the keyboard doesn't follow strands keyboard and screen-reader users.
Not when: a component that only ever appears in one place.
Check: reused components use `@container`; no `order:` or grid placement that contradicts source order.
