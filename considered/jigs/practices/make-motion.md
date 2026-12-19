# Make · motion

[motion-01] Animate what answers a person's action (opening, expanding, confirming) and keep unprompted motion to one orchestrated moment.
Why: response motion shows what changed; entrance effects on every section are noise and read as generated.
Not when: the motion is the content (a demo, a story) and the record says so.

[motion-02] Animate transform and opacity (and filter or clip-path where they stay smooth); don't animate width, height, top, left, margin or padding.
Why: layout properties make the browser recalculate the page on every frame, which stutters on ordinary phones.
Not when: a size change is the point and is small and local; then measure it and use a transform-based technique if it stutters.
Check: no transitions or keyframes on layout properties.

[motion-03] Let duration follow distance and consequence: about 100–150 ms to acknowledge an action, 150–300 ms for a routine state change, 300–500 ms for an overlay or layout change, 500–800 ms only for the one authored moment. Exits run faster than entrances.
Why: slower feedback feels like lag; a duration that matches how far and how much things change makes cause and result readable.
Not when: the motion explains a larger change of place (a sheet arriving, a page turning) that needs its own timing.
Check: acknowledgements (hover, press) are 150 ms or less and routine state changes 300 ms or less; no exit is slower than its entrance.
