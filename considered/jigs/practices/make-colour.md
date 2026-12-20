# Make · colour

[colour-08] Theme the browser's own surfaces from the palette: text selection, the caret, scrollbar colours, focus rings and the browser bar (`theme-color`, matched to the top surface per scheme). Theme them; don't restyle their shape.
Why: these parts ship with browser defaults that belong to no design system, so they are where a built page most often looks assembled; changing their form instead breaks familiar affordances.
Not when: a surface that deliberately uses the platform look throughout.
Check: `::selection`, `caret-color` and `scrollbar-color` take palette values; focus rings use the action colour; a `theme-color` meta matches the top surface.