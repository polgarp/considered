# Make · colour

[colour-08] Theme the browser's own surfaces from the palette: text selection, the caret, scrollbar colours, focus rings and the browser bar (`theme-color`, matched to the top surface per scheme). Theme them; don't restyle their shape.
Why: these parts ship with browser defaults that belong to no design system, so they are where a built page most often looks assembled; changing their form instead breaks familiar affordances.
Not when: a surface that deliberately uses the platform look throughout.
Check: `::selection`, `caret-color` and `scrollbar-color` take palette values; focus rings reach 3:1 against every surface they appear on; a `theme-color` meta matches the top surface; a dark surface sets `color-scheme: dark` so form controls and scrollbars follow.

[colour-09] Give each colour one job and never let it carry meaning alone, and measure contrast against the surface each thing actually sits on: control edges at 3:1, dividers as their own quieter role.
Why: an accent that marks actions, selection and decoration at once stops meaning anything, colour alone fails colour-blind readers, and a field border that disappears on its tinted card makes the form unreadable.
Not when: an expressive persuade surface may use colour as atmosphere, as long as actions and states still read without it.
Check: every status has a word or icon as well as a colour; links in running text are marked by more than colour; text over an image is measured against its worst area or sits on a scrim; input and control borders reach 3:1 against their background; dividers use their own token.
