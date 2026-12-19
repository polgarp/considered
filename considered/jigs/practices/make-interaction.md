# Make · interaction

[interaction-03] Gate hover effects on devices that can hover (`@media (hover: hover)`), and size touch targets for coarse pointers.
Why: on touch screens hover styles stick after a tap and hide what changed; small targets that work with a mouse fail with a thumb.
Not when: the hover state only repeats information that is visible anyway.
Check: hover rules sit inside `@media (hover: hover)`; interactive targets are at least 44px on coarse pointers.
