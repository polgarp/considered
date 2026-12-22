# Direct · system

[system-01] Build tokens in two tiers: primitives named for what they are (a ramp like `green-700`), and semantic roles named for their job (`action`, `text-muted`, `surface-raised`) that point to primitives. Components use only the semantic roles. Build colour primitives as perceptual ramps (OKLCH or similar), with steps that carry text equally light across hues, so contrast follows step distance; hover and pressed shades are named steps, never opacity or a colour computed inside a component.
Why: when a pigment doubles as the action colour, every later change becomes a hunt; roles let a theme, a dark mode or a rebrand change one mapping instead of every component.
Not when: a one-off panel with no system to grow into; then name tokens by role and skip the primitive tier.
Check: no component rule references a primitive or a raw value; every semantic token points to a primitive; each concept has one name; icons come from one set with one stroke and take `currentColor`; no tint is made with opacity over an unknown surface; names stay true if the value changes (no pixel values, versions or in-jokes in token names).
