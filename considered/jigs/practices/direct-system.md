# Direct · system

[system-01] Build tokens in two tiers: primitives named for what they are (a ramp like `green-700`), and semantic roles named for their job (`action`, `text-muted`, `surface-raised`) that point to primitives. Components use only the semantic roles.
Why: when a pigment doubles as the action colour, every later change becomes a hunt; roles let a theme, a dark mode or a rebrand change one mapping instead of every component.
Not when: a one-off panel with no system to grow into; then name tokens by role and skip the primitive tier.
Check: no component rule references a primitive or a raw value; every semantic token points to a primitive; each concept has one name; icons come from one set with one stroke and take `currentColor`.
